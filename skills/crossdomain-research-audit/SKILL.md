---
name: crossdomain-research-audit
description: Use to audit cross-domain ideas against equivalent prior art, assess engineering value and scientific contribution, and design falsifiable diagnostics, baselines and experiments.
---

# Research and engineering audit

Read [audit rubric](references/audit-rubric.md) for substantial comparisons. State the exact claim and intended use (engineering utility, scientific novelty, or both). Do not equate a new source discipline, term, or implementation wrapper with a new mechanism.

Search both target and source domains using mechanism synonyms, operational rules, problem settings, predecessor methods and implementations. Trace references where possible. Compare closest work by information observed, state, decision rule, intervention timing, constraints, outputs and evaluation. Verify actual content, distinguish inspected papers from leads, and document coverage. Classify overlap as equivalent, partial, different, or unresolved with reasons. Absence of results is not proof of novelty.

Red-team the design: structural mismatch, unavailable runtime information, cheaper equivalent, confounders, negative effects, scale and resource costs. For engineering, compare existing reliable patterns, implementation burden, observability and operational risks. For research, specify the contribution beyond nearest methods and what evidence would disprove it. Reject or downgrade weak claims; feed unresolved issues back to search or design.

Design a minimal discriminating test before full benchmarks: representative failures, competing causes, simple baselines, identical input access and comparable budgets, metrics and predefined failure criteria. Add oracle analysis only to separate diagnosable headroom; explicitly define oracle access, annotation and leakage controls. Plan ablations and negative regimes if justified. Record runtime, calls and token costs for LLM systems when relevant. Distinguish planned vs run experiments and measured vs hypothesized outcomes.

Deliver closest-work table, strongest objection, engineering or novelty assessment, go/revise/stop recommendation, validation plan and residual uncertainty. Never invent citations or empirical results.
