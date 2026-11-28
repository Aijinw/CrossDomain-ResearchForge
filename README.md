<div align="center">
  <img src="assets/hero.svg" alt="CrossDomain ResearchForge" width="100%" />

  <h3>The next breakthrough may come from outside your field.</h3>
  <p>Rethink intelligent systems through the knowledge, theories and practices of other disciplines.</p>

  [![Agent Skills](https://img.shields.io/badge/Agent_Skills-Modular-0F766E?style=flat-square)](#skills) [![Codex](https://img.shields.io/badge/Codex-supported-26354A?style=flat-square)](#quick-start) [![Claude Code](https://img.shields.io/badge/Claude_Code-supported-26354A?style=flat-square)](#quick-start)

  **English** · [简体中文](README.zh-CN.md) · [Quick start](#quick-start) · [Examples](#ideas-in-action)
</div>

## The idea

**LLMs are new. Many of the problems we ask them to solve are not.**

LLMs increasingly take on parts of human work: interpreting information, making judgments, planning and executing tasks. But the workflows around those capabilities need not be invented from scratch. Society, mature organizations and scientific disciplines have long developed ways to search for evidence, allocate resources, manage uncertainty, coordinate work and correct errors.

When building an Agentic Search system, must we start with a planner, a retriever and a verifier? What could we learn instead from investigative journalism, intelligence analysis, clinical diagnosis or decision theory? Which mechanisms remain useful when the worker is an LLM, and which should disappear when computation replaces human constraints?

**CrossDomain ResearchForge** is a set of research skills for exploring these questions. It starts from the underlying problem rather than the current architecture, investigates theories and real-world mechanisms beyond the target field, and reconstructs them as testable algorithms, workflows or systems.

<img src="assets/en/paradigm.svg" alt="Three knowledge sources feed mechanism discovery and system rethinking" width="100%" />

The motivation comes from LLMs, agents, RAG, search and NLP; the method also applies to machine learning, software engineering, distributed systems and other computing research. The aim is not to imitate humans or nature, but to understand **why a mechanism works and whether its conditions still hold**.

## Two ways to explore

| Mechanism transfer | System rethinking |
| :--- | :--- |
| Start with a concrete bottleneck. Discover how other disciplines solve structurally similar problems. | Start with a goal, not a presumed architecture. Study how complete real-world processes operate and redesign the system. |
| Change a decision rule, representation, search policy or recovery mechanism. | Rethink information flow, decision rights, interfaces, feedback and allocation of work. |
| Example: adapt sequential decision principles to search stopping. | Example: redesign evidence investigation without assuming every human role needs an Agent. |

A third entry point is a broad research field: discover unresolved problems from evidence before choosing either path. Both paths can produce research hypotheses or practical engineering improvements; usefulness and novelty are evaluated separately.

## Ideas in action

### 01 — Agentic Search: when is another search worth it?

Instead of adding another LLM confidence check, abstract the problem as deciding whether to acquire more information under uncertainty and a limited budget. Explore information economics, optimal stopping, information foraging and sequential diagnosis. Compare their assumptions, then design an observable decision rule that weighs evidence gaps, expected benefit and retrieval cost.

[Explore the worked design example →](examples/agentic-search.md#english)

### 02 — LLM workflows: who should decide what, and with which information?

Instead of giving every stage its own Agent, investigate documented organizational workflows, evidence handling, quality control and exception management. Identify the real dependencies, then assign semantic judgments to models, invariants to code, state to structured storage and escalation to appropriate tools or people.

[Explore the worked system-design example →](examples/system-design.md#english)

*These are illustrative designs, not measured results or completed literature reviews.*

## How it works

<img src="assets/en/research-flow.svg" alt="Adaptive research loop: abstraction, parallel target and cross-domain exploration, mechanism extraction, transfer and review" width="100%" />

Explore three complementary sources of knowledge: **theory** (scientific models and algorithms), **practice** (documented enterprise, institutional and engineering workflows), and **nature** (biological, cognitive and physical mechanisms). Follow newly discovered terminology and references, rather than only searching concepts the model already knows. Study original sources, implementation details, assumptions, alternatives and failure cases before committing to a design.

The research principles are simple:

- **Problem before architecture.** Do not confuse the current implementation with the problem.
- **Mechanisms before metaphors.** Explain operational behavior, not just resemblance.
- **Discovery before confirmation.** Seek unfamiliar terminology, rival explanations and negative evidence.
- **Reconstruct, not imitate.** Retain, replace, combine or remove mechanisms according to target constraints.
- **Evidence before claims.** Distinguish facts, inferences and untested hypotheses; compare against simpler solutions.

## Quick start

Requires Git and Python 3. Install for Codex, Claude Code, or both:

```bash
git clone https://github.com/Aijinw/CrossDomain-ResearchForge.git
cd CrossDomain-ResearchForge
python scripts/install.py --target both --scope user
```

Use `--target codex` or `--target claude` for a single client. For project-only installation:

```bash
python scripts/install.py --target both --scope project --dest /path/to/project
```

The installer copies skills to `.agents/skills/` (Codex) or `.claude/skills/` (Claude Code), under your home directory or the specified project. Existing directories are skipped; back up your local edits before using `--force` to replace them. You can also copy the skill folders manually. Start a new session after installation.

In Codex, invoke `$crossdomain-research`; in Claude Code, try `/crossdomain-research`. Exact discovery and invocation depend on the client version. Then describe your problem in your own language:

> Study why multi-hop RAG commits to incorrect intermediate evidence. Do not assume another verification model is the solution. Explore documented investigation and evidence-control practices, relevant decision and control theories, and target-domain baselines. Compare alternative mechanisms, their observability requirements, costs and failure modes. Propose the smallest justified change or explain why none is warranted.

For broad research, ask for deep discovery of a field and its problems. For a narrower request, invoke one of the skills below. Actual external research requires search and source-reading tools; inspecting code and running experiments require their own tools and permissions. The skills themselves do not provide those services.

## Skills

| Skill | Purpose |
| :--- | :--- |
| [`crossdomain-research`](skills/crossdomain-research/SKILL.md) | Coordinate an adaptive research or system-design task |
| [`crossdomain-problem-discovery`](skills/crossdomain-problem-discovery/SKILL.md) | Discover problems, diagnose failures and abstract constraints |
| [`crossdomain-mechanism-search`](skills/crossdomain-mechanism-search/SKILL.md) | Explore theory, practice and nature; mine mechanisms from evidence |
| [`crossdomain-transfer-design`](skills/crossdomain-transfer-design/SKILL.md) | Transfer local mechanisms or rethink whole workflows |
| [`crossdomain-research-audit`](skills/crossdomain-research-audit/SKILL.md) | Challenge assumptions, compare prior work and design discriminating tests |

Each skill is self-contained with an on-demand reference guide. The coordinator can operate independently; installing all five provides more detailed guidance. Outputs follow the task: problem maps, evidence-linked mechanism cards, workflow designs or research hypotheses, not a mandatory report format.

---

Inspired by ResearchForge v0.1.0; attribution and original license notice in [NOTICE](NOTICE). No performance or novelty guarantees are made. If a source cannot be inspected, or an experiment has not been run, say so explicitly.
