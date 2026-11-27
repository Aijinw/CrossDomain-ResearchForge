<div align="center">
  <img src="assets/hero.png" alt="CrossDomain ResearchForge — Discover mechanisms beyond your field" width="100%" />
  <h3>Think beyond your discipline. Design with evidence.</h3>
  <p>Cross-disciplinary mechanism discovery &amp; transfer for computer science research and engineering.</p>
  <a href="https://github.com/Aijinw/CrossDomain-ResearchForge/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Aijinw/CrossDomain-ResearchForge?style=flat-square&amp;color=14b8a6" /></a>
  <img alt="5 modular skills" src="https://img.shields.io/badge/Agent%20Skills-5-2563eb?style=flat-square" />
  <img alt="Codex" src="https://img.shields.io/badge/Codex-supported-334155?style=flat-square" />
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude%20Code-supported-c47f56?style=flat-square" />
  <p><a href="README.zh-CN.md">简体中文</a> · <a href="#quick-start">Quick Start</a> · <a href="#showcase">Showcase</a> · <a href="#how-it-works">Methodology</a> · <a href="#skills">Skills</a></p>
</div>

> What if a useful mechanism for your technical problem already exists in another field?

CrossDomain ResearchForge is a modular set of Agent Skills that helps researchers and engineers discover mechanisms in science, economics, management, institutions and mature engineering practice — then translate those mechanisms into testable algorithms, workflows and systems. It is designed for **AI, LLMs, Agentic Search, NLP, RAG, distributed systems, software engineering, security, HCI and beyond**.

## Quick Start

```bash
git clone https://github.com/Aijinw/CrossDomain-ResearchForge.git
cd CrossDomain-ResearchForge
python scripts/install.py --target both --scope user
```

Use `$crossdomain-research` in Codex or `/crossdomain-research` in Claude Code, then describe your problem. Client discovery depends on version and configuration. See [installation and usage](docs/quick-start.md) for single-client, project-local and update options.

```text
Explore how an agent should decide when to stop searching.
Diagnose existing failure modes, discover mechanisms outside AI,
trace their original sources, and propose testable alternatives.
Do not assume cross-domain transfer is novel or beneficial.
```

## Why CrossDomain?

<img src="assets/paradigm.svg" alt="Target-domain research combined with cross-domain mechanism discovery" width="100%" />

Ordinary literature review identifies existing techniques. CrossDomain complements it with a structured search for **how other fields solve problems with similar constraints**. The aim is not a collection of analogies, but an operational rule with evidence, assumptions, costs and failure boundaries.

| From | To |
| --- | --- |
| Familiar keywords | New terminology and independent search branches |
| Broad interdisciplinary analogies | Documented mechanisms and decision rules |
| Premature commitment to one solution | Competing explanations and alternatives |
| An attractive architecture | An implementable design with a discriminating test |

## Showcase

The following are **illustrative research tasks and candidate designs, not measured results or claims of novelty**. Each case shows the expected reasoning structure and what would need to be verified.

<table>
<tr><td width="50%" valign="top"><a href="examples/agentic-search.md"><img src="assets/showcase-search.svg" alt="Search control: search or stop" width="100%" /></a><h3>Agentic Search</h3><p>When should an agent stop searching?</p><p>Explore information value, optimal stopping and information foraging; compare adaptive acquisition with fixed budgets.</p><a href="examples/agentic-search.md">Explore case →</a></td><td width="50%" valign="top"><a href="examples/multi-hop-rag.md"><img src="assets/showcase-rag.svg" alt="Evidence paths and conflict" width="100%" /></a><h3>RAG &amp; Reasoning</h3><p>How can we prevent intermediate evidence errors from propagating?</p><p>Explore provenance, competing hypotheses and reversible decisions.</p><a href="examples/multi-hop-rag.md">Explore case →</a></td></tr>
<tr><td valign="top"><a href="examples/agent-workflow.md"><img src="assets/showcase-workflow.svg" alt="Decision authority and exception routing" width="100%" /></a><h3>Agentic Systems</h3><p>How should a workflow allocate decision rights and verification?</p><p>Investigate process management, exception handling and separation of responsibilities.</p><a href="examples/agent-workflow.md">Explore case →</a></td><td valign="top"><a href="examples/distributed-systems.md"><img src="assets/showcase-systems.svg" alt="Fault detection and adaptive monitoring" width="100%" /></a><h3>Computer Systems</h3><p>How can a distributed service detect faults efficiently?</p><p>Explore sequential diagnosis, reliability engineering and adaptive monitoring.</p><a href="examples/distributed-systems.md">Explore case →</a></td></tr>
</table>

## How it works

<img src="assets/workflow.png" alt="Research workflow: problem abstraction, target and cross-domain search, mechanism transfer and audit" width="100%" />

The coordinator adapts the route to your goal, rather than forcing every task through a fixed pipeline. Search in the target field and outside it; expand terminology from actual sources, extract operational mechanisms, and revisit assumptions when evidence contradicts them. Research tasks prioritize novelty and falsifiability; engineering tasks prioritize practical utility and system constraints.

## Knowledge landscape

<img src="assets/domain-map.png" alt="Open map of scientific, social, institutional and engineering domains" width="100%" />

Explore theories, primary studies, textbooks, standards, public institutional procedures, engineering blogs, postmortems and implementations. These are discovery routes, not a fixed list of disciplines or a bundled knowledge database. See the [domain atlas](docs/domain-atlas.md) and [search playbook](skills/crossdomain-mechanism-search/references/search-playbook.md).

## Skills

| Skill | Capability | Research artifact |
| --- | --- | --- |
| [`crossdomain-research`](skills/crossdomain-research/SKILL.md) | Coordinate, route and iterate | Research plan and ledger |
| [`crossdomain-problem-discovery`](skills/crossdomain-problem-discovery/SKILL.md) | Diagnose, discover and abstract | [Problem card](templates/problem-card.md) |
| [`crossdomain-mechanism-search`](skills/crossdomain-mechanism-search/SKILL.md) | Discover terminology, sources and mechanisms | [Mechanism card](templates/mechanism-card.md) |
| [`crossdomain-transfer-design`](skills/crossdomain-transfer-design/SKILL.md) | Translate mechanisms into technical interventions | [Solution blueprint](templates/transfer-design.md) |
| [`crossdomain-research-audit`](skills/crossdomain-research-audit/SKILL.md) | Compare prior art, challenge and design tests | [Audit report](templates/research-audit.md) |

Use the coordinator or invoke individual skills. References are loaded on demand. The artifacts are optional templates for reusable research records, not an automatically generated file format.

## Research principles

**Mechanisms over metaphors.** Extract the actual process and rule.  
**Evidence over speculation.** Trace claims to inspected sources.  
**Discovery over confirmation.** Search for alternatives and counterevidence.  
**Transfer over imitation.** Adapt constraints; do not copy human roles mechanically.  
**Falsification over persuasion.** Compare against simple baselines and define failure conditions.

## Documentation & evaluation

| Start here | Deep dive |
| --- | --- |
| [Quick start](docs/quick-start.md) | [Research methodology](docs/methodology.md) |
| [Example tasks](examples/README.md) | [Domain atlas](docs/domain-atlas.md) |
| [Research templates](templates/README.md) | [Evaluation protocol](evals/README.md) |

The evaluation protocol compares no-skill, original-skill and revised-skill conditions under matched budgets. **Evaluation is proposed, not completed.** Skills require the host agent's available search, source-reading and execution tools; they do not provide an independent search engine or guarantee novelty.

## Roadmap & contributing

- [x] Five modular skills and detailed research playbooks
- [x] Bilingual documentation, illustrative cases and reusable templates
- [ ] Publish reproducible research runs and comparative evaluations
- [ ] Expand the domain atlas using verified source trails
- [ ] Test additional installation and agent integrations

Contributions are welcome via issues or pull requests, especially reproducible cases, failure analyses, verified domain resources and improvements to the research protocol.

## Credits

Adapted from ResearchForge v0.1.0; see [NOTICE](NOTICE) for the original MIT copyright and permission notice.
