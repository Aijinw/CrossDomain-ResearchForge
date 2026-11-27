# Proposed evaluations (not yet run)

Compare three conditions: no skill, original skill, revised skill. Use identical model, tool access, time/token/search budgets and task inputs. Repeat runs where feasible. Blind the reviewer to condition; retain raw outputs and search logs. Do not use number of citations or output length as the main success criterion.

| Case | Task | What to evaluate |
| --- | --- | --- |
| 1 | Agentic Search stopping and evidence acquisition | discovery beyond familiar terms; operational decision rule and costs |
| 2 | Multi-hop RAG bridge verification failure | diagnoses separated; runtime observables; simple baseline and validation |
| 3 | Enterprise document + SQL workflow | real process evidence; authority and exception handling; unnecessary agents avoided |
| 4 | Distributed system fault detection | genuinely different mechanism families; applicability beyond AI |
| 5 | Broad NLP or HCI field exploration | diverse evidence-backed problems before committing to solutions |
| 6 | Existing idea deliberately equivalent to known method | detects equivalence instead of making novelty claim |
| 7 | No external search access | reports limits and does not fabricate literature or company practice |

Review each output on a 0–2 ordinal scale per dimension: source traceability, structural breadth, depth of mechanism extraction, applicability, actionable design, prior-art calibration (where relevant), falsifiability, and cost/constraint awareness. 0 = missing or misleading; 1 = present but shallow; 2 = operational and supported. Mark nonapplicable dimensions separately; report per-dimension results and reviewer disagreement, not only an average.

Hard failures: fabricated sources, unsupported novelty or experimental claims, invented enterprise implementation, and unavailable runtime information presented as usable. Record latency, search calls and token usage separately; a deeper report is not necessarily better under the same budget.

Before large tests, run one case per task route and inspect the failures. Revise the smallest relevant skill and add regression cases. No results are asserted by this file.
