"""Pure business logic; no network calls, personal fields or vendor dependencies."""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from math import hypot, isfinite
from typing import Mapping, Iterable

def number(value: object, label: str) -> Decimal:
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError(f"{label} must be numeric") from None
    if not result.is_finite() or result < 0:
        raise ValueError(f"{label} must be finite and nonnegative")
    return result

def identifiers(items: Iterable[str]) -> None:
    seen = set()
    for item in items:
        if not isinstance(item, str) or not item.strip() or item in seen:
            raise ValueError("Identifiers must be nonempty strings and unique")
        seen.add(item)

@dataclass(frozen=True)
class WorkOrder:
    id: str
    kind: str
    status: str
    technician: str = ""

@dataclass(frozen=True)
class Technician:
    id: str
    status: str

@dataclass(frozen=True)
class Stop:
    id: str
    x: float
    y: float
    priority: int = 0

    def __post_init__(self):
        if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and isfinite(v)
                   for v in (self.x, self.y)):
            raise ValueError("Coordinates must be finite numbers")
        if not isinstance(self.priority, int) or isinstance(self.priority, bool) or self.priority < 0:
            raise ValueError("Priority must be a nonnegative integer")

def productivity(orders: Iterable[WorkOrder], weights: Mapping[str, object],
                 target: object = 3, include_zero: bool = False) -> dict:
    """Score completed work only; explicitly choose whether zero scorers enter mean."""
    orders = list(orders)
    identifiers(o.id for o in orders)
    target = number(target, "target")
    if target <= 0:
        raise ValueError("target must be positive")
    weights = {key: number(value, key) for key, value in weights.items()}
    scores: dict[str, Decimal] = {}
    completed = 0
    for order in orders:
        if order.status not in {"completed", "pending", "cancelled"}:
            raise ValueError(f"Unknown status: {order.status}")
        if order.status == "completed":
            if not order.technician.strip():
                raise ValueError("Completed order requires a technician identifier")
            if order.kind not in weights:
                raise ValueError(f"No weight for {order.kind}")
            scores[order.technician] = scores.get(order.technician, Decimal(0)) + weights[order.kind]
            completed += 1
        elif include_zero and order.technician.strip():
            scores.setdefault(order.technician, Decimal(0))
    if not include_zero:
        scores = {key: value for key, value in scores.items() if value > 0}
    total = sum(scores.values(), Decimal(0))
    mean = total / len(scores) if scores else Decimal(0)
    return {"completed": completed, "scores": {k: str(v) for k, v in sorted(scores.items())},
            "total": str(total), "average": str(mean.quantize(Decimal("0.01"))),
            "target": str(target), "eligible_technicians": len(scores),
            "met_target": sum(v >= target for v in scores.values())}

def roster(technicians: Iterable[Technician]) -> dict:
    technicians = list(technicians)
    identifiers(t.id for t in technicians)
    groups = {key: [] for key in ("active", "off", "unavailable")}
    for tech in technicians:
        if tech.status not in groups:
            raise ValueError(f"Unknown roster status: {tech.status}")
        groups[tech.status].append(tech.id)
    count = len(technicians)
    return {"total": count, "active": len(groups["active"]),
            "active_percent": round(len(groups["active"]) * 100 / count, 2) if count else 0,
            "groups": {key: sorted(ids) for key, ids in groups.items()}}

def plan_route(stops: Iterable[Stop], start: tuple[float, float] = (0, 0),
               capacity: int | None = None) -> dict:
    """Greedy nearest-neighbor route, prioritizing higher priorities first.
    Coordinates are abstract Cartesian units; not road distance or travel time.
    """
    remaining = list(stops)
    identifiers(s.id for s in remaining)
    if len(start) != 2:
        raise ValueError("Start must have two coordinates")
    origin = Stop("origin", *start)
    if capacity is not None and (not isinstance(capacity, int) or isinstance(capacity, bool) or capacity < 0):
        raise ValueError("Capacity must be a nonnegative integer")
    limit = len(remaining) if capacity is None else capacity
    x, y = origin.x, origin.y
    distance = 0.0
    route = []
    while remaining and len(route) < limit:
        chosen = min(remaining, key=lambda s: (-s.priority, hypot(s.x-x, s.y-y), s.id))
        distance += hypot(chosen.x-x, chosen.y-y)
        route.append(chosen.id)
        remaining.remove(chosen)
        x, y = chosen.x, chosen.y
    return {"route": route, "unassigned": sorted(s.id for s in remaining),
            "distance_units": round(distance, 3)}
