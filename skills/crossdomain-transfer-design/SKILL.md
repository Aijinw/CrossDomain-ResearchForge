---
name: crossdomain-transfer-design
description: Use to translate external mechanisms or documented real-world workflows into concrete algorithms, data structures, interfaces, control policies, or system designs.
---

# Mechanism transfer design

Read [transfer patterns](references/transfer-patterns.md) for complex designs. Start from the target problem, baseline and evidence-backed mechanism cards. Treat source mechanisms as candidates, not mandatory solutions.

Map source to target states, observations, actions, objectives, constraints, costs, feedback and termination. Identify assumptions that transfer, fail, or require adaptation. Human incentives, institutional restrictions or biological costs may not apply; compute, tokens, context limits, reliability and data permissions may dominate instead.

Explore alternatives: direct reuse, abstraction/adaptation, selective component replacement, combinations of complementary mechanisms, or no change. Prefer the smallest intervention that addresses the causal bottleneck. Do not add modules or agents solely to mirror a source practice. Compare non-LLM and simpler alternatives.

For an algorithm specify input, required observables, state, decision rule or pseudocode, output, update, termination, error cases, estimated overhead and unknown parameters. For a workflow specify responsibilities, data contracts, visibility, control authority, transitions, exceptions, fallback and audit. Preserve provenance and link claims to source evidence. Explicitly check whether necessary information exists at decision time; avoid oracle leakage.

Produce a concrete design delta relative to baseline, alternatives and rejection rationale, falsifiable predicted effects, failure regimes, tradeoffs and a minimal discriminating test. Mark illustrative scores/thresholds as tunable proposals, not results. If no candidate transfers, explain why and return to search or recommend the existing approach. Novelty requires a separate prior-art check.
