<div align="center">
  <img src="assets/hero.svg" alt="CrossDomain ResearchForge" width="100%" />

  <h3>下一次技术突破，可能来自你的研究领域之外。</h3>
  <p>从其他学科的理论、自然机制与现实实践中，重新思考智能系统的设计。</p>

  [![Agent Skills](https://img.shields.io/badge/Agent_Skills-%E6%A8%A1%E5%9D%97%E5%8C%96-0F766E?style=flat-square)](#研究能力) [![Codex](https://img.shields.io/badge/Codex-%E6%94%AF%E6%8C%81-26354A?style=flat-square)](#快速开始) [![Claude Code](https://img.shields.io/badge/Claude_Code-%E6%94%AF%E6%8C%81-26354A?style=flat-square)](#快速开始)

  [English](README.md) · **简体中文** · [快速开始](#快速开始) · [研究案例](#从思想到技术)
</div>

## 核心思想

**LLM 是新的，但它需要解决的许多问题并不是新的。**

LLM 正在承担原本由人完成的部分认知、判断、规划与执行工作。但是，围绕这些能力运行的流程，并不一定需要从零发明。人类社会、成熟组织和各个科学领域，早已发展出大量处理信息、组织协作、分配资源、应对不确定性和纠正错误的机制。

例如，设计 Agentic Search 时，我们一定要从 Planner、Retriever、Verifier 等现有 AI 模块出发吗？新闻调查、情报研判、临床诊断、决策科学究竟是如何处理复杂信息获取问题的？当执行者从人变为 LLM 后，哪些机制仍然有效，哪些由于计算机系统的特点反而可以被省略？

**CrossDomain ResearchForge** 是围绕这一思想构建的科研与技术设计 Skills。它从问题本身出发，而不是被当前技术架构限制；通过跨学科广搜、原始资料深挖和现实机制研究，将其他领域的有效知识重构为可实现、可检验的算法、工作流与系统。

<img src="assets/zh/paradigm.svg" alt="科学理论、现实实践和自然机制共同支持机制迁移与系统重构" width="100%" />

它的灵感来自 LLM、Agent、RAG、搜索与 NLP，但同样适用于机器学习、软件工程、分布式系统等计算机领域。目标不是模仿人类或自然界，而是理解**机制为什么有效，以及它的成立条件在目标系统中是否依然存在**。

## 两种探索路径

| 局部机制迁移 | 整体系统重构 |
| :--- | :--- |
| 从具体技术瓶颈出发，寻找其他领域处理相似结构问题的机制。 | 从任务目标出发，不预设现有架构合理，研究真实世界的完整处理流程。 |
| 改进决策规则、知识表示、检索策略或错误恢复机制。 | 重新设计信息流、决策权限、职责分配、接口和反馈关系。 |
| 例如：将序贯决策机制转化为搜索终止策略。 | 例如：重新设计证据调查流程，而不是为每个人类角色增加一个 Agent。 |

还可以从一个开放的研究领域开始，先依据证据发现真正值得研究的问题，再选择合适的探索路径。科研创新与工程优化均可使用，但技术价值与学术原创性需要分别判断。

## 从思想到技术

### 01 — Agentic Search：下一次搜索是否值得执行？

不急于增加 LLM 置信度判断，而是将问题抽象为不确定性和有限预算下的信息获取决策。进入信息经济学、最优停止、信息觅食与序贯诊断等研究领域，比较机制的成立条件，再设计能够结合证据缺口、预期收益和检索成本的可执行策略。

[查看完整的机制迁移示例 →](examples/agentic-search.md#中文)

### 02 — LLM Workflow：谁应该在什么时候、基于什么信息作出判断？

不为每个工作环节直接增加一个 Agent，而是研究真实组织流程、证据处理、质量控制与异常管理规范。理解任务之间的依赖关系，然后将语义判断交给模型，确定性约束交给程序，状态交给结构化存储，必要时交给专用工具或人工处理。

[查看完整的系统重构示例 →](examples/system-design.md#中文)

*上述案例为说明性设计，并非已经完成的文献综述或实测成果。*

## 如何研究

<img src="assets/zh/research-flow.svg" alt="问题抽象、双向探索、机制深挖、技术重构与审查反馈的研究闭环" width="100%" />

围绕问题选择三类知识来源：**科学理论**（科学模型、数学与算法）、**现实实践**（企业、社会制度、专业规范与工程流程）、**自然机制**（生物、认知与物理系统）。不仅使用模型已知的概念进行搜索，还要通过阅读资料、发现新术语、追踪引用，主动进入原本陌生的领域。在确定方案前，研究原始来源、运行过程、成立条件、替代方法和失效边界。

研究原则：

- **问题先于架构。** 不把当前技术实现等同于问题本身。
- **机制先于类比。** 不满足于表面相似，追问真实的运行规则。
- **发现先于论证。** 主动寻找未知术语、竞争性解释和反面证据。
- **重构而非模仿。** 根据目标约束保留、替换、组合或舍弃外部机制。
- **证据先于结论。** 区分事实、推断与假设，对比更简单的解决方案。

## 快速开始

需要 Git 和 Python 3。安装至 Codex 和 Claude Code：

```bash
git clone https://github.com/Aijinw/CrossDomain-ResearchForge.git
cd CrossDomain-ResearchForge
python scripts/install.py --target both --scope user
```

只安装一个客户端时，将 `both` 替换为 `codex` 或 `claude`。仅安装到指定项目：

```bash
python scripts/install.py --target both --scope project --dest /path/to/project
```

脚本将 Skills 复制到用户目录或项目目录的 `.agents/skills/`（Codex）与 `.claude/skills/`（Claude Code）。默认跳过已有目录；更新前备份本地修改，再使用 `--force` 替换。也可手动复制 Skill 目录。安装后建议新开会话。

Codex 中输入 `$crossdomain-research`，Claude Code 中可尝试 `/crossdomain-research`；具体识别和调用方式取决于客户端版本。随后直接描述研究任务：

> 研究多跳 RAG 为什么会基于错误的中间证据继续检索，不预设增加验证模型就是答案。探索真实调查与证据控制流程、相关决策和控制理论，以及 RAG 领域的已有方法。比较候选机制、所需信息、成本和失效条件，给出有依据的最小改进方案；如果没有值得引入的机制，也请明确说明。

开放式研究可以要求深度探索某个领域及其真实问题；具体任务可以独立调用下方 Skill。联网研究需要搜索与资料读取工具，代码检查和实验需要对应环境及权限，Skills 本身不提供这些服务。

## 研究能力

| Skill | 用途 |
| :--- | :--- |
| [`crossdomain-research`](skills/crossdomain-research/SKILL.md) | 自适应协调研究与系统设计任务 |
| [`crossdomain-problem-discovery`](skills/crossdomain-problem-discovery/SKILL.md) | 问题发现、失败诊断与多视角抽象 |
| [`crossdomain-mechanism-search`](skills/crossdomain-mechanism-search/SKILL.md) | 探索理论、实践和自然机制，深挖真实证据 |
| [`crossdomain-transfer-design`](skills/crossdomain-transfer-design/SKILL.md) | 迁移局部机制或重新设计整体系统 |
| [`crossdomain-research-audit`](skills/crossdomain-research-audit/SKILL.md) | 审查假设、已有工作、技术价值与验证方式 |

每个 Skill 均有按需加载的参考指南。总入口可以独立使用，安装全部五个 Skill 可以获得更详细的阶段指导。输出根据任务选择问题地图、证据支持的机制卡、工作流方案或可检验的研究假设，不强制生成固定格式的长报告。

---

本项目参考 ResearchForge v0.1.0，原始来源及许可声明见 [NOTICE](NOTICE)。不承诺性能提升或学术原创性；无法获取的资料、未执行的实验必须明确标记。
