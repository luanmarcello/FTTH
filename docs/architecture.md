# Architecture / Arquitetura

```
Synthetic or authorized local JSON
             |
       CLI validation
             |
       pure core functions
        /       |       \
 productivity roster   route
        \       |       /
          JSON report
```

## Input contract / Contrato

| Field | Type | Meaning |
| --- | --- | --- |
| weights | object | Service kind to nonnegative decimal weight |
| target | number | Positive score threshold; default 3 |
| include_zero | boolean | Include zero-score technician IDs appearing in orders; default false |
| technicians | array | Objects with id and status (active/off/unavailable) |
| work_orders | array | id, kind, status (completed/pending/cancelled), technician ID |
| stops | array | id, x, y and optional nonnegative integer priority |
| start | array | Two finite Cartesian coordinates, default [0,0] |
| capacity | integer or null | Maximum number of stops, default unlimited |

Identifiers must be unique within each collection. Completed orders require a technician and a defined kind weight. These three modules are independent: roster status does not automatically constrain productivity or routing. Coordinates are abstract units and the route does not return to the origin. Complexity O(n²) for greedy routing.

## Future extensions

1. CSV adapters with validation and local anonymization.
2. Scheduling with multiple technicians, skill and time-window constraints.
3. Road-distance provider interface, only with consent and authorized data.
4. Reporting and optional AI adapters with explicit data handling.

The initial release deliberately contains no Field Service API, live integrations, AI model calls, web dashboard or customer data. The CI workflow is ready for future publication but has not been executed on GitHub.
