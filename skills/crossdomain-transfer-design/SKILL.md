---
name: crossdomain-transfer-design
description: Translate cross-disciplinary mechanisms into algorithms or redesign entire computing workflows using explicit information flow, decisions, state, implementation choices and constraints.
---

# Transfer mechanisms; rethink systems

Start with evidence-linked source mechanisms and target objectives. If source details are unverified, treat the design as a conditional hypothesis. Read [transfer patterns](references/transfer-patterns.md) for detailed design.

## Mechanism transfer

Map source and target observations, states, actions, dependencies, objectives, feedback and constraints. Identify why the source mechanism works and what does not transfer. Consider direct reuse, adapted rules, representation changes, local replacement, combinations or no transfer. Compare a minimal change and a simpler baseline before adding complexity.

## System rethinking

Reconstruct the task lifecycle from real objectives rather than current modules or human job titles. Compare documented source workflows and extract essential decision points, required information, handoffs, authority, failure handling and feedback. Remove stages that only address source-specific constraints; preserve legal, security, privacy and domain constraints where applicable. Compare at least genuinely different plausible architectures when useful, including the existing design.

Allocate each responsibility by capability: deterministic logic for checkable invariants and state transitions; retrieval/data systems for stored evidence; small models for suitable bounded classification/scoring when validated; LLMs for semantic interpretation or open-ended reasoning; external tools or humans where capabilities or accountability require them. Avoid redundant judgments, hidden state, circular dependencies and loss of essential context. Verify each node can observe what it needs at execution time. Separate recording a decision explicitly from proving that the decision is correct.

Specify concrete inputs, outputs, state, data structures, interfaces, decisions, transitions, invalidation/recovery, error boundaries, expected overhead and observability. Include pseudocode or diagrams only when useful. Explain exactly which original stages are retained, replaced, merged, removed or added, and why. State falsifiable expected benefits, limitations and alternatives. Do not claim improved performance or novelty without evidence.
