# Multi-hop RAG — Evidence propagation

**Illustrative design; not an executed study.**

**Task:** Diagnose how an incorrect intermediate entity or relation contaminates subsequent retrieval.

**Abstractions:** information dependency, reversible commitments, decision under conflicting observations.

**External leads:** provenance analysis, competing hypotheses, fault isolation and feedback control. Inspect source methods and distinguish independence of documents from independence of claims.

**Candidate design:** store evidence-to-claim links, competing bridge candidates and commitment state. When a new observation contradicts a committed bridge, invalidate affected downstream evidence and selectively reopen retrieval. Compare a simple direct-anchor path before adding any validator.

**Test:** compare direct retrieval, direct anchor, fixed validation and conditional recovery under identical retrieval/call budgets. Stratify by whether the original bridge is correct and whether relevant evidence is recoverable. Record intervention precision, recovery success, EM/F1 and latency. If recovery opportunities are rare or false retractions dominate, do not deploy the mechanism. Novelty is unresolved.
