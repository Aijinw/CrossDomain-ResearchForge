---
name: crossdomain-research-audit
description: Challenge cross-domain research ideas and system designs, check evidence and mechanism-level prior work, compare simpler alternatives, and design falsifiable tests.
---

# Challenge, do not merely confirm

Read [audit rubric](references/audit-rubric.md) for deeper review. State the proposed claim and distinguish engineering utility from scientific novelty. Treat a cross-domain origin as neither proof of correctness nor proof of novelty.

1. Verify that the source mechanism is actually supported by inspected evidence. Distinguish observed practice, prescription, analogy and inference. Identify missing assumptions.
2. Stress-test the structural mapping. Ask what happens if source-specific human constraints, incentives, observability or feedback do not hold in the target. Check required runtime data, dependency conflicts and error propagation.
3. Search prior art by operational mechanism, synonyms and adjacent tasks rather than titles. Compare objectives, observations, decision rule, state, timing, failure handling and evaluation. Mark incomplete coverage; absence of search results cannot establish originality.
4. Compare with the existing system, a simpler intervention and a no-change baseline. Consider extra LLM calls, latency, resources, maintainability, safety and reliability. For engineering, existing effective mechanisms can be adopted even without novelty.
5. Propose the smallest diagnostic that distinguishes rival explanations. Set falsifiable hypotheses, representative cases, matched budgets, controls, measurements and failure criteria. Use controlled component comparisons before broad benchmarks where appropriate; never imply unrun experiments were executed.

Return a decision (retain, refine, reuse as baseline, reject, or unresolved), strongest objections, evidence, uncertainties and targeted next steps. If major assumptions fail, send the design back to problem discovery or mechanism search rather than defending it. Avoid invented citations, novelty claims and measured improvements.
