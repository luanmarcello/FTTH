"""Read synthetic/local JSON and return machine-readable report."""
import argparse
import json
import sys
from pathlib import Path
from .core import WorkOrder, Technician, Stop, productivity, roster, plan_route

def run(data: dict) -> dict:
    return {
        "productivity": productivity([WorkOrder(**r) for r in data["work_orders"]],
                                    data["weights"], data.get("target", 3),
                                    data.get("include_zero", False)),
        "roster": roster([Technician(**r) for r in data["technicians"]]),
        "route": plan_route([Stop(**r) for r in data["stops"]],
                            tuple(data.get("start", [0, 0])), data.get("capacity")),
    }

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input JSON file")
    args = parser.parse_args(argv)
    try:
        result = run(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
