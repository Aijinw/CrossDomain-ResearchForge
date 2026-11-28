# Agentic Search — deciding when to search again

Illustrative design, not an executed literature review or experimental result. / 说明性案例，未执行文献检索或实验。

[English](#english) · [中文](#中文) · [Home](../README.md) · [主页](../README.zh-CN.md)

## English

**Problem.** An iterative search system may keep retrieving redundant information or stop before resolving a critical evidence gap. The failure could also originate in the query generator or answer synthesis; diagnose paired traces before attributing it to stopping.

**Abstraction.** A decision maker acquires imperfect information at a cost. It must choose among stopping, querying an existing lead, exploring a new source, or checking a contradiction. The value of further information is unknown at decision time.

**Discovery routes (search leads, not verified findings).**

| Route | Search terms | What to investigate |
| --- | --- | --- |
| Theory | value of sample information, optimal stopping, sequential decision | What belief and utility model is required? |
| Practice | investigative reporting verification workflow, clinical test selection | How are information gaps and conflicting findings handled? Which procedures are mandatory? |
| Related computing | adaptive retrieval, search termination, budgeted retrieval | What equivalent policies exist? |

Follow newly discovered terms and inspect original sources. Do not assume a formal expected-utility calculation is possible with an uncalibrated LLM.

**Candidate reconstruction.** Keep a state of unresolved claims, source IDs, conflicting evidence and remaining budget. Generate candidate queries and associate each with a concrete gap. Rank actions by an estimated marginal gap-resolution benefit minus retrieval cost; use an ordinal proxy if utility is not calibrated. Stop only according to a defined policy: required gaps addressed, no plausible beneficial action under budget, or budget exhausted. In the last two cases, mark unresolved claims instead of treating stopping as evidence sufficiency. Code enforces budget and state; the model assesses semantic gaps. A simpler baseline is fixed rounds or gap-only stopping.

**Discriminating test.** Under identical retriever, generator and token/time budget, compare fixed-round, gap-only and benefit-cost policies. Measure final answer quality, supporting evidence coverage, premature stops and cost; inspect failure cases involving misleading gap estimates. If benefit-cost offers no consistent advantage, retain the simpler policy. Prior-art search is required before any novelty claim.

## 中文

**问题。** 迭代搜索可能反复获取冗余资料，也可能在关键证据缺失时过早结束。问题还可能出在查询生成或最终答案整合，应先对照检索轨迹，避免将所有错误归因于终止策略。

**抽象。** 决策者需要付出成本获取不完美的信息，并在结束搜索、沿已有线索查询、探索新来源、核查矛盾等动作之间选择。下一步信息的实际价值在决策时未知。

| 探索路线（待检索） | 关键词 | 深挖问题 |
| --- | --- | --- |
| 科学理论 | value of sample information, optimal stopping, sequential decision | 需要什么信念模型和效用假设？ |
| 现实实践 | investigative reporting verification workflow, clinical test selection | 如何处理信息缺口与矛盾？哪些流程是强制性的？ |
| 计算机领域 | adaptive retrieval, search termination, budgeted retrieval | 是否已有等价策略？ |

应继续从资料中发现新术语、追踪原始来源，而不是仅凭概念名称得出结论。不假定未经校准的 LLM 能精确计算期望效用。

**候选重构。** 维护待解决的主张、来源 ID、矛盾证据、剩余预算；每个候选查询对应具体信息缺口。根据预期缺口解决收益与检索成本排序，无法校准效用时使用明确的序数代理指标。终止条件区分关键缺口已解决、预算内没有可能有益的动作、预算耗尽；后两者应标注未解决问题，而非直接宣称证据充足。程序管理状态和预算，模型判断语义缺口。保留固定轮次、仅按缺口终止等简单基线。

**最小验证。** 固定检索器、生成器和计算预算，对比固定轮次、缺口终止和收益成本策略；测量答案质量、支撑证据覆盖、过早终止比例和成本。重点分析收益估计错误的情况。若复杂策略不能带来稳定收益，则保留简单方法。声称创新前必须完成机制级先行工作核查。
