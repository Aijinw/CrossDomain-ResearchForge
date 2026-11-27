# Problem lenses

Use lenses as prompts to uncover different structural problems. Invent new lenses when needed.

| Lens | Questions |
| --- | --- |
| Information | What is missing, ambiguous, duplicated, stale, inaccessible or distorted? |
| Decision | What action is chosen, on which evidence, under what uncertainty? |
| Control | What state changes, what feedback exists, where can errors propagate or recover? |
| Resource | Which costs dominate? Is verification or exploration worth its opportunity cost? |
| Organization | Who has responsibility, information access, authority and accountability? |
| Representation | What must be stored, compressed, composed, updated or retrieved? |
| Adaptation | How does changing context invalidate prior assumptions or plans? |
| Reliability | Which failures are detectable, reversible, correlated or catastrophic? |

For each abstraction record structural correspondences and non-correspondences. The same task can admit different abstractions at different levels. For example, a RAG failure may be due to query formulation, misleading evidence, decision timing, or insufficient context; each implies a different search route. Do not conclude which cause dominates without diagnostics.

For tasks involving LLMs, distinguish capability limitations from information availability, tool contracts, orchestration, system policy, and data quality. Do not force a multi-agent solution merely because the human workflow involves multiple people.
