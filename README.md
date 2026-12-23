# FTTH Automation Toolkit

**Version 0.1.0**

A dependency-free Python toolkit for fiber field-service planning. It provides configurable productivity scoring, workforce availability summaries and a deterministic priority-aware route heuristic. No vendor integration, credentials, real customer data or network access is required.

## Quick start

Python 3.10+. From the project root:

```sh
python -m ftth_toolkit.cli examples/demo.json
python -m unittest discover -s tests -v
```

Optional installation: `python -m pip install .` (build dependencies may need network access). After installation: `ftth-toolkit examples/demo.json`.

## Components

- **Productivity:** weights and target are inputs, only completed work contributes, optional zero-score inclusion applies to technician IDs present in orders.
- **Roster:** active/off/unavailable workforce counts and active percentage.
- **Routing:** priorities descending, nearest unvisited stop (Euclidean distance), optional stop count capacity, deterministic ID tie break.
- **CLI:** JSON input and JSON output; malformed inputs return nonzero status.

Input contract and limitations: [architecture](docs/architecture.md). Brazilian Portuguese: [README.pt-BR.md](README.pt-BR.md).

## Example output

The fictional demo produces 3 completed orders, 2.00 points, 1.00 average, 2 of 3 technicians active (66.67%) and a three-stop proposed route. These values are examples only, not operational benchmarks.

## Scope and data safety

The planner is a heuristic, not a road routing engine. It does not model travel times, service windows, skills or real traffic. Review any plans manually. Do not publish customer identifiers, addresses, coordinates, company records, credentials or material you do not own. Use synthetic fixtures in contributions.

## License

MIT (see LICENSE). The project was published with the owner's explicit approval.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
