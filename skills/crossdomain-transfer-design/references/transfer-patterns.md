# Transfer patterns

## Mechanism-to-implementation mapping

| Source component | Target analogue | Availability | Adaptation |
| --- | --- | --- | --- |
| State | explicit system state or representation | runtime, offline, unavailable | required schema |
| Observation | evidence, tool results, telemetry | decision-time availability | measurement/proxy |
| Action | query, route, update, escalation | action interface | deterministic or model-based |
| Rule | policy, scoring, constraint or procedure | inputs known? | algorithm/threshold |
| Feedback | observation after action | timing/reliability | rollback, correction, learning |
| Cost | time, compute, calls, risk | measurable? | budget and objective |

## Design modes

- Direct reuse: existing formal rule is compatible; establish parameters and assumptions.
- Adaptation: preserve the causal principle but substitute observables or decision procedure.
- Composition: combine complementary rules only when each addresses a distinct failure and interactions are understood.
- Inversion or simplification: remove source-specific bureaucracy or redundant steps; use deterministic automation where possible.

Example (illustrative, not a novelty claim): in an iterative evidence search, consider expected reduction of decision risk per query cost. The original quantity may be unavailable; use a calibrated proxy and compare to fixed-budget and confidence-based stopping. If the proxy cannot predict useful evidence, reject the policy rather than adding an unexplained LLM judge.

## Deliverable

Problem and baseline; mechanism evidence; mapping and invalid assumptions; changed components; state and interfaces; executable rule or workflow; error/recovery; costs; alternative designs; predictions and falsification; open parameters and required resources.
