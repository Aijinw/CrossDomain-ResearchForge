# Problem lenses

Use only lenses that expose a meaningful alternative explanation or search direction.

| Lens | Questions |
| --- | --- |
| Information | What is missing, duplicated, delayed, distorted or in conflict? Who can observe it? |
| Decision | What choices must be made, when, using which observations and uncertainty? |
| Control | What state is committed? What feedback detects and corrects error? |
| Resources | What is scarce? What is the cost of extra work or a wrong decision? |
| Organization | Which decisions need independence, shared information or escalation? |
| Representation | How are knowledge, dependencies and provenance expressed or updated? |
| Adaptation | What changes over time? What can be learned or reused safely? |
| Reliability | How do failures propagate? What can be detected or recovered? |

## Example: multi-hop retrieval errors

Observed failure might be an incorrect final answer after a targeted query. Competing explanations include a wrong anchor, correct anchor but failed retrieval, missing evidence after retrieval, or answer synthesis error. Inspect traces or paired-prefix replay before attributing the error to verification. Abstract as information acquisition after a provisional commitment; sequential decisions with imperfect observations; feedback control after a wrong state transition; or risk-sensitive allocation of verification effort. Each framing leads to different literature and practical mechanisms.

## Problem card

- Objective and unit of analysis:
- Actual baseline and observed evidence:
- Expected vs. observed behavior:
- Rival causes and diagnostic that separates them:
- Hard constraints (available information, resources, environment):
- Structural abstractions (at least competing ones when appropriate):
- Plain-language search questions:
- What remains unknown:
