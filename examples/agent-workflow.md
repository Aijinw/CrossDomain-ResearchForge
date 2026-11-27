# Agentic systems — Decision rights and exceptions

**Illustrative design; not an executed study.**

**Task:** Design a workflow for enterprise question answering over documents and structured data, with authorization and auditable outputs.

**Abstractions:** information routing, decision authority, exception handling and quality assurance.

**External leads:** business process management, separation of duties, exception management and reliability practice. Use documented procedures and official engineering sources; do not invent internal corporate workflows.

**Candidate design:** route the question by data and policy needs; apply deterministic access checks; execute retrieval or parameterized queries; retain source references and validate only risk-relevant invariants. Escalate missing permissions or contradictory evidence instead of creating an agent for every human role.

**Test:** compare against a conventional deterministic workflow and an unrestricted model-driven workflow. Measure answer correctness, unauthorized access attempts, exception coverage, traceability, latency and maintenance burden. Verify access control outside the model. The goal is engineering utility, not necessarily novelty.
