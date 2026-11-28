# Transfer and system reconstruction patterns

| Pattern | Use |
| --- | --- |
| Direct reuse | Formal assumptions and runtime signals are compatible. |
| Adaptation | Preserve the decision principle; replace unavailable observations with justified proxies. |
| Local intervention | Replace a specific bottleneck without rebuilding the system. |
| Composition | Combine complementary mechanisms; test conflicts and overhead. |
| Structural transfer | Reorganize information flow, control, authority or feedback. |
| Simplification | Remove human-specific handoffs or redundant model calls where safe. |
| No transfer | Mechanism does not fit, adds cost without value, or is already adequately implemented. |

## Workflow allocation checklist

For each necessary decision, write: purpose, inputs available then, output and consumer, decision owner, possible error, validation signal, correction action, cost. Ask whether another node already has the needed information; whether a single model call can make compatible judgments; whether independent checks are needed and have genuinely independent evidence; whether code can enforce structural constraints without semantic inference. Do not assume a smaller model is adequate without task-specific validation.

A typed state transition or explicit evidence ID provides traceability, not semantic correctness. Conversely, an LLM judgment can be explicit and auditable if it has a defined contract and recorded evidence, even though its correctness remains uncertain. Design the two properties separately.

## Transfer blueprint

- Source mechanism and evidence; target bottleneck and baseline.
- Source→target mapping and broken assumptions.
- Alternative designs, including the minimal intervention/no-change baseline.
- Selected state, required observations, actions, transition rules and interfaces.
- Responsibility allocation; what is retained/replaced/merged/removed.
- Failure handling, conflict resolution, rollback or safe stopping.
- Added compute, latency, storage or human overhead; observability and security.
- Predicted effect, failure boundary and discriminating test.

For system-wide redesign add a before/after information-flow and dependency map. Keep only fields useful to the requested deliverable.
