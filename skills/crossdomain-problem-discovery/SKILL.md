---
name: crossdomain-problem-discovery
description: Use to map research fields, understand real-world tasks or system workflows, diagnose technical failures, and construct problem abstractions for cross-domain mechanism discovery.
---

# Problem discovery

Select the path matching the request: field, system failure, or task/workflow. Do not invent evidence of failures. Read [problem lenses](references/problem-lenses.md) when exploring unfamiliar or complex problems.

For a field: identify task settings, historical changes, representative method families, benchmarks, conflicting results and practical limitations. Search different terminology and source families; distinguish observed limitations, author speculation, and gaps in your own coverage. Prefer issues tied to reproducible failures or explicit tradeoffs.

For a system: trace input, state, decisions, information access, output, feedback and costs. Compare observed versus expected behavior. Use provided artifacts and identify multiple plausible causes. Propose diagnostics that distinguish causes; avoid treating all failures as model incapability.

For a workflow: reconstruct how people or existing systems accomplish the task end-to-end. Identify work items, handoffs, responsibility, information rights, decision authority, exceptions, verification and accountability. Separate task-essential stages from constraints specific to humans or existing institutions. Compare deterministic components, LLM components and human oversight.

Build several alternative abstractions, e.g. sequential information acquisition, uncertain inference, resource allocation, process control, representation, coordination or learning. Preserve what is observable, what is hidden, when decisions occur, and what errors cost. Generate search formulations using functional descriptions, not only AI terms. Choose abstractions by structural correspondence, not superficial similarity.

Deliver prioritized problem cards: objective, baseline, evidence, observed or hypothesized failure, competing explanations, diagnostic, constraints, candidate abstractions, search questions and unresolved gaps. For broad tasks retain multiple candidates and explain selection. Do not assume the user needs an original algorithm if the goal is engineering.
