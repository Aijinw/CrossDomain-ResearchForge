# Agentic Search — When to stop?

**Illustrative design; not an executed study.**

**Task:** Decide whether another search call is worthwhile under incomplete evidence and a limited budget.

**Abstractions:** sequential decision under uncertainty; allocation of search effort; diagnosis with competing hypotheses.

**External leads to investigate:** value of information, optimal stopping, information foraging. Start with literature discovery for each; trace original formalizations and assumptions. A calibrated estimate of future evidence gain is not automatically available to an LLM.

**Candidate design:** maintain unresolved claims, source diversity, remaining budget and estimated risk. Compare search actions by estimated reduction in decision loss relative to cost; allow stop or abstain. Start with an inexpensive heuristic using observable features instead of assuming calibrated uncertainty.

**Test:** matched-budget comparison against fixed rounds, confidence stopping and existing adaptive retrieval. Measure answer accuracy, evidence coverage, calls, latency and premature termination. Reject if added decisions consume resources without improving the quality–cost frontier. Prior-art search for equivalent policies is required.
