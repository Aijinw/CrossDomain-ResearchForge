<div align="center">
  <img src="assets/hero.png" alt="CrossDomain ResearchForge 跨学科机制发现与迁移" width="100%" />
  <h3>突破学科边界，以证据驱动科研创新与系统设计。</h3>
  <a href="https://github.com/Aijinw/CrossDomain-ResearchForge/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/Aijinw/CrossDomain-ResearchForge?style=flat-square&amp;color=14b8a6" /></a>
  <img alt="5 Skills" src="https://img.shields.io/badge/Agent%20Skills-5-2563eb?style=flat-square" />
  <img alt="Codex" src="https://img.shields.io/badge/Codex-supported-334155?style=flat-square" />
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude%20Code-supported-c47f56?style=flat-square" />
  <p><a href="README.md">English</a> · <a href="#快速开始">快速开始</a> · <a href="#研究案例">研究案例</a> · <a href="#研究方法">研究方法</a> · <a href="#skills">Skills</a></p>
</div>

> 当前技术问题的有效解决机制，是否早已存在于另一个学科？

CrossDomain ResearchForge 是一套面向计算机科学的跨学科机制发现与知识迁移 Skills。从真实问题、业务流程、已有系统或研究领域出发，广泛探索自然科学、经济学、管理学、社会制度、工程实践等领域，将其中有证据支撑的机制转化为可实现、可比较、可证伪的技术方案。适用于 AI、LLM、Agentic Search、NLP、RAG、分布式系统、软件工程、安全、HCI 等方向。

## 快速开始

```bash
git clone https://github.com/Aijinw/CrossDomain-ResearchForge.git
cd CrossDomain-ResearchForge
python scripts/install.py --target both --scope user
```

Codex 中使用 `$crossdomain-research`，Claude Code 中使用 `/crossdomain-research`，然后输入任务。具体调用行为取决于客户端版本与配置；详见[安装和使用](docs/quick-start.md)。

```text
研究 Agentic Search 应在什么时候终止搜索。
先诊断已有方法的失败模式，再从 AI 之外寻找机制，
追踪原始资料，提出可验证的替代方案，不预设迁移一定有效。
```

## 为什么需要 CrossDomain？

<img src="assets/paradigm.svg" alt="目标领域与跨学科机制探索相结合" width="100%" />

项目不是替代常规文献调研，而是将**学科外部的机制搜索**系统化。重点是原问题、成立条件、决策规则、代价及失败边界，而非简单地将外部理论名称附加到既有技术上。

| 常见局限 | CrossDomain 的处理方式 |
| --- | --- |
| 依赖熟悉的技术术语 | 从检索结果递归发现新术语与学科 |
| 宽泛的理论类比 | 提取真实机制、操作规则与约束 |
| 过早认定问题和答案 | 保留竞争性解释、主动搜索反例 |
| 只提出看起来合理的架构 | 输出可执行设计与区分性验证方案 |

## 研究案例

以下为**说明性研究案例与候选方案**，不是已运行的评测或原创性结论。

<table>
<tr><td width="50%" valign="top"><a href="examples/agentic-search.md"><img src="assets/showcase-search.svg" alt="动态搜索控制" width="100%" /></a><h3>Agentic Search</h3><p>何时继续搜索，何时终止？</p><p>信息价值、最优停止、信息觅食。</p><a href="examples/agentic-search.md">查看案例 →</a></td><td width="50%" valign="top"><a href="examples/multi-hop-rag.md"><img src="assets/showcase-rag.svg" alt="多跳证据路径" width="100%" /></a><h3>RAG &amp; Reasoning</h3><p>如何处理证据冲突和错误传播？</p><p>证据来源、竞争性假设、可撤销决策。</p><a href="examples/multi-hop-rag.md">查看案例 →</a></td></tr>
<tr><td valign="top"><a href="examples/agent-workflow.md"><img src="assets/showcase-workflow.svg" alt="任务分配与异常处理" width="100%" /></a><h3>Agentic Systems</h3><p>如何设计信息流、职责、验证和异常处理？</p><p>流程管理、例外管理、职责分离。</p><a href="examples/agent-workflow.md">查看案例 →</a></td><td valign="top"><a href="examples/distributed-systems.md"><img src="assets/showcase-systems.svg" alt="自适应故障监测" width="100%" /></a><h3>Computer Systems</h3><p>如何优化故障检测与恢复？</p><p>序贯诊断、可靠性工程、自适应监测。</p><a href="examples/distributed-systems.md">查看案例 →</a></td></tr>
</table>

## 研究方法

<img src="assets/workflow.png" alt="问题抽象、双向搜索、机制迁移与审查闭环" width="100%" />

根据任务动态选择路径与深度。并行考虑目标领域既有方法与外部机制，从实际资料扩展术语、追踪来源、提取机制、验证迁移条件。失败时重新搜索、重构或淘汰方案。科研任务优先检查原创性与可证伪性；工程任务优先考察效用与系统约束。

## 跨学科知识版图

<img src="assets/domain-map.png" alt="科学、社会制度、工程与产业实践的开放知识导航" width="100%" />

搜索范围包括原始论文、教材、行业标准、公开业务规范、企业工程博客、事故复盘及开源实现。它不是封闭的学科分类或内置数据库。详见[学科导航](docs/domain-atlas.md)与[搜索策略](skills/crossdomain-mechanism-search/references/search-playbook.md)。

## Skills

| Skill | 核心能力 | 研究产物 |
| --- | --- | --- |
| [`crossdomain-research`](skills/crossdomain-research/SKILL.md) | 路由、协调、反馈与质量控制 | 研究计划与证据记录 |
| [`crossdomain-problem-discovery`](skills/crossdomain-problem-discovery/SKILL.md) | 问题发现、诊断、多视角抽象 | [问题卡](templates/problem-card.md) |
| [`crossdomain-mechanism-search`](skills/crossdomain-mechanism-search/SKILL.md) | 广搜、术语扩展、深挖机制 | [机制卡](templates/mechanism-card.md) |
| [`crossdomain-transfer-design`](skills/crossdomain-transfer-design/SKILL.md) | 机制迁移、算法及系统设计 | [方案蓝图](templates/transfer-design.md) |
| [`crossdomain-research-audit`](skills/crossdomain-research-audit/SKILL.md) | 查重、反证、实验设计 | [审查报告](templates/research-audit.md) |

支持完整协调入口与独立 Skill 调用；参考文档按需加载。模板用于复用研究记录，并非自动写入文件的强制格式。

## 研究原则

**机制优于类比。** 提取真实流程与决策规则。  
**证据优于猜测。** 追溯已读取的原始来源。  
**探索优于确认。** 寻找竞争方案与反例。  
**迁移优于模仿。** 重构机制而非机械复制人类职责。  
**证伪优于论证。** 对照简单基线并定义失败条件。

## 文档与评估

| 使用 | 深入研究 |
| --- | --- |
| [安装与调用](docs/quick-start.md) | [研究方法](docs/methodology.md) |
| [案例导航](examples/README.md) | [学科与搜索资源](docs/domain-atlas.md) |
| [研究产物模板](templates/README.md) | [评估规范](evals/README.md) |

计划在相同模型、工具与预算下对比无 Skill、原 Skill 和新版 Skill。**目前评估尚未运行。** Skills 依赖宿主提供的搜索、阅读和执行能力，不自带搜索引擎，不保证原创性。

## 路线图与贡献

- [x] 五个模块化 Skill 与详细研究方法
- [x] 双语 README、示例与研究模板
- [ ] 公开真实运行记录与对照评测
- [ ] 根据可核验资料扩展学科导航
- [ ] 测试更多安装渠道与 Agent 集成

欢迎通过 Issue 或 Pull Request 提供真实案例、失败分析、权威资料及研究流程改进建议。

## 来源

参考 ResearchForge v0.1.0，原项目 MIT 版权与许可声明见 [NOTICE](NOTICE)。
