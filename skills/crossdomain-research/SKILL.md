---
name: crossdomain-research
description: Explore beyond a computing field to discover research problems, mine scientific and real-world mechanisms, rethink systems and workflows, and develop evidence-grounded technical solutions. Useful for LLMs, RAG, search, agents, NLP and other computing domains.
---

# CrossDomain ResearchForge

## First principle

The underlying problem is bigger than its current implementation. LLMs may take over parts of human cognitive work; mature organizational procedures and scientific mechanisms are potential design resources, not templates to copy. Investigate why they work, then decide what to retain, replace, combine or discard. Do not treat human-like roles or additional LLM calls as inherently useful.

## Select the research path

- **Open discovery**: for a field or research direction, establish the landscape, find evidence of unresolved problems and choose worthwhile questions. Do not prematurely propose a solution.
- **Mechanism transfer**: for a bottleneck, diagnose causes, abstract the structural problem and discover external mechanisms that could improve a specific decision or component.
- **System rethinking**: for a workflow, task or architecture, begin with the task's real objective and constraints. Study how other systems actually perform the end-to-end task. Redesign information flow, decision rights, state, responsibility and feedback; retain existing components only when justified.
- **Audit**: for an idea or design, challenge its assumptions, compare equivalent prior work and alternatives, and design discriminating tests.

Paths can be combined and used independently. Infer depth and goal from the user: quick orientation, focused exploration, or deep discovery; engineering value and scientific novelty are separate objectives. Respect requested scope and existing artifacts.

## Run the relevant stages

1. Establish objective, baseline, observed failures, constraints and missing evidence. Read available code, traces or papers before attributing causes.
2. Abstract the problem from several angles, preserving difficult constraints. For whole systems, reconstruct the actual task lifecycle without assuming the current modules.
3. Investigate target-domain baselines and external knowledge. Explore theory, documented practice and natural mechanisms where relevant; discover new domains and terms through search results, citations and implementations. Alternate broad exploration and deep inspection; do not stop after a list of familiar concepts.
4. Extract how mechanisms actually operate: observations, decision rules, actions, dependencies, feedback, assumptions, costs and failure boundaries. For practice, trace the real procedure and its rationale. Reject name-only analogies.
5. Translate promising mechanisms into alternative designs. Allocate tasks among deterministic code, small models, LLMs, tools and humans according to capability, observability and cost, not source roles. Include minimal change and no-change baselines.
6. Challenge the proposal. Check evidence, structural fit, feasible runtime inputs, simpler alternatives, prior art and value. If a gap undermines it, revisit the relevant stage or reject the design. Stop at a supported deliverable, justified search saturation or budget limit; disclose residual gaps.

For focused/deep work read [research protocol](references/protocol.md). If installed, consult sibling skills `crossdomain-problem-discovery`, `crossdomain-mechanism-search`, `crossdomain-transfer-design`, `crossdomain-research-audit` at relevant stages. If absent, use the steps above; do not claim independent agents were invoked unless actually invoked.

Maintain lightweight research state: objectives, competing explanations, search branches and terms, inspected sources, candidate/rejected mechanisms, decisions and unresolved gaps. Use available workspace files if useful and authorized; otherwise track in context. Report evidence-linked findings and actionable designs, not a mandatory long report. Distinguish sourced facts, inferences and hypotheses; if external tools are unavailable, mark research unperformed. Never fabricate citations, company processes, novelty or experimental results.
