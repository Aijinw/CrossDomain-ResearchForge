# Search and mechanism mining playbook

## Source discovery

Select sources based on the problem. Examples are routes, not tools guaranteed available:

| Route | Potential sources |
| --- | --- |
| Target & adjacent computing | ACL Anthology, OpenReview, ACM DL, IEEE Xplore, arXiv, DBLP, GitHub, technical reports |
| Cross-disciplinary scholarship | Google Scholar, Semantic Scholar, OpenAlex, Crossref, discipline-specific journals and textbooks |
| Natural and health sciences | PubMed, review papers, primary experimental studies, public clinical guidelines |
| Social sciences and economics | working papers, journals, academic books, government research |
| Institutional practice | official manuals, decision procedures, standards, regulation, audit and investigation reports |
| Industrial practice | engineering blogs, architecture docs, process guides, open source implementations, incident postmortems |

Use official documentation or original publications when possible. Secondary reviews help locate sources, but cannot establish unseen details. Check publication dates, source credibility, provenance, conflicts and retractions when relevant.

## Search expansion

For each active problem formulation generate query families:

- Target technique + failure condition; search established methods and simpler baselines.
- Plain structural problem, without target jargon (e.g. costly sequential evidence acquisition under uncertainty).
- Domain-native terminology discovered in abstracts, bibliographies, glossaries and documentation.
- Mechanism name + algorithm/protocol/model/implementation/assumptions.
- Mechanism name + limitations/failure/critique/comparison/negative results.
- Source mechanism + target-domain synonyms to identify equivalent prior art.

Follow references backward and subsequent citing work forward when accessible. Follow organizational process docs to supporting standards and actual case studies. Cross-check multiple independent sources for contested claims. Branch when a new term, rival mechanism or overlooked discipline materially changes the search. Do not count mirrored publications as independent evidence.

## Coverage ledger

Record branch, query or discovery route, tool/source, date, inspected items, leads, exclusions, new terminology, status and gaps. Mark searched / inspected / blocked / unsearched. Do not imply exhaustive coverage. Stop at task satisfaction, low marginal discovery, or budget/tool limits; preserve unresolved high-value paths.

## Mechanism card

- M-ID and evidence links (with section, page or locatable passage if available).
- Original task, context and objective.
- States/actors, observations, actions, triggering conditions and decision rule.
- Transition, feedback, termination and failure handling.
- Preconditions, cost, evidence of effectiveness and limitations.
- Rival mechanism, counterexamples and known target-field uses.
- Target structural fit, non-correspondences, missing observables, potential benefit/cost.
- Disposition: investigate, transfer, conventional baseline, rejected, or unresolved; rationale.
