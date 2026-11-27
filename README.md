# CrossDomain ResearchForge

**From problems to mechanisms, from mechanisms to research and engineering.**

CrossDomain ResearchForge 是一套面向计算机科学及相关领域的跨学科研究与技术设计 Skills。它从真实问题、任务、系统或研究领域出发，探索其他学科的理论、自然机制、社会制度、产业实践与工程系统，将其中有证据支持的机制转化为可实现、可比较、可证伪的技术方案。

适用于人工智能、LLM、Agentic AI、NLP、RAG、机器学习、分布式系统、软件工程、安全、HCI 等方向，不限定特定技术或应用领域。

## 为什么需要它？

只在目标领域内部检索，容易重复既有方法；只列出其他学科的概念，又容易得到缺乏可执行性的类比。本项目关注问题背后的结构，以及其他领域在相似约束下实际采用的机制。

它不要求模仿人类或自然界，也不假设跨学科迁移必然创新。重点是找到机制成立的条件、作用过程、代价与失败边界，并检验这些条件在计算机系统中是否成立。

## 可以解决什么问题？

| 起点 | 研究目标 | 主要产出 |
| --- | --- | --- |
| 一个研究领域 | 发现值得解决的问题 | 证据支持的问题地图、候选研究问题 |
| 一个具体瓶颈 | 发现外部解决机制 | 机制地图、原始资料、迁移候选 |
| 一个业务或系统需求 | 设计合理的整体流程 | 业务状态、信息流、控制流、职责、异常处理 |
| 一个已有方案 | 优化或检验方案 | 替代机制、最近工作、反例与验证计划 |
| 一个创新想法 | 检查研究价值 | 机制级先行工作对照、可证伪实验 |

## 研究流程

```mermaid
flowchart TD
    A[领域 / 问题 / 系统 / 方案] --> B[界定目标与真实约束]
    B --> C[问题发现与多视角抽象]
    C --> D[目标领域基线与跨域广搜]
    D --> E[术语扩展与来源追踪]
    E --> F[机制深挖与反例分析]
    F --> G[机制迁移与方案设计]
    G --> H[先行工作与可行性审查]
    H --> I[研究假设 / 工程方案 / 实验计划]
    H -->|发现已有方案或迁移失败| C
    F -->|发现新分支或证据缺口| D
```

各阶段可独立调用；协调入口根据任务选择路径和深度，不强制执行完整流程。开放式研究在预算允许时进行多轮扩展；明确的工程任务可以直接复用已知机制。未完成的检索、未读到的来源、未执行的实验必须显式标记。

## Skills

| Skill | 用途 |
| --- | --- |
| [`crossdomain-research`](skills/crossdomain-research/SKILL.md) | 研究路由、探索计划、阶段协调与质量控制 |
| [`crossdomain-problem-discovery`](skills/crossdomain-problem-discovery/SKILL.md) | 领域发展、任务分解、故障诊断和多视角问题抽象 |
| [`crossdomain-mechanism-search`](skills/crossdomain-mechanism-search/SKILL.md) | 跨学科搜索、术语发现、来源追踪、机制与反例挖掘 |
| [`crossdomain-transfer-design`](skills/crossdomain-transfer-design/SKILL.md) | 机制映射、方案组合、算法与系统设计 |
| [`crossdomain-research-audit`](skills/crossdomain-research-audit/SKILL.md) | 机制级先行工作核查、工程评估和实验设计 |

每个 Skill 带有按需读取的 `references/`，用于详细方法与输出规范。协调入口独立安装时可以执行基础研究流程；完整安装可获得各阶段的详细方法。

## 安装

```bash
git clone https://github.com/Aijinw/CrossDomain-ResearchForge.git
cd CrossDomain-ResearchForge
python scripts/install.py --target both --scope user
```

只安装 Codex 或 Claude Code，将 `both` 替换为 `codex` 或 `claude`。默认用户级路径分别为 `~/.agents/skills/` 和 `~/.claude/skills/`。安装到项目：

```bash
python scripts/install.py --target both --scope project --dest /path/to/project
```

项目级路径分别为 `.agents/skills/` 和 `.claude/skills/`。Windows 路径可写为 `"C:/path/to/project"`。仅安装单个 Skill 可添加 `--skill crossdomain-research`（可重复指定）。默认跳过已存在的目录；更新前请备份，再使用 `--force`。也可以手动复制相应 Skill 文件夹。安装后建议新开会话。

以上安装方式沿用仓库现有脚本；实际发现与调用行为取决于客户端版本和配置。需要联网研究时，请为 Agent 提供搜索和来源读取能力；需要检查实现或执行实验时，还需要对应代码与运行环境。Skills 本身不提供搜索引擎、数据库连接或实验执行器。

## 使用示例

Codex 中可尝试 `$crossdomain-research`，Claude Code 中可尝试 `/crossdomain-research`，随后给出研究任务。也可直接描述目标并要求调用对应 Skill。

**开放式研究：**

> 梳理 Agentic Search 的发展和实际失败模式，从信息科学、经济学、情报分析、医学诊断及其他新发现的领域探索搜索控制机制。不要预设答案；先扩展术语和证据，再提出可检验的候选机制。

**业务系统设计：**

> 为企业知识问答与结构化数据查询设计端到端处理流程。分析真实业务人员如何受理、查证、复核和升级异常，比较成熟企业实践与软件系统中的实现。输出状态、信息流、决策规则、接口和异常处理，而非直接增加多个 Agent。

**研究方案核查：**

> 检查这个证据验证机制是否已被其他名称的工作实现。比较决策规则、所需信息、干预时机、代价与失效条件；设计能区分候选机制和简单基线的实验。

## 预期输出

根据任务选择输出，而不是强制生成固定长度的报告：问题及失败模式、搜索记录与覆盖边界、来源证据与机制卡、候选方案及淘汰理由、实现设计、最近工作对照、验证计划。引用能够实际定位的资料，区分来源事实、迁移推断和未验证假设。

## 评估与边界

[评估方案](evals/README.md) 提供有 Skill / 无 Skill 的对照评测方法。该方案尚未执行，不代表已取得性能提升。跨学科迁移可能无效或已有等价工作；没有搜索结果不能证明原创性。若缺乏搜索或执行工具，只提供明确标记的未验证分析和后续检索计划。

## 来源

本项目参考 ResearchForge v0.1.0 的研究阶段划分和跨领域机制迁移思路，并为独立使用重新组织。原项目 MIT 许可及版权声明见 [NOTICE](NOTICE)。
