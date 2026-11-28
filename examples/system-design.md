# LLM Workflow — rethink the entire system

Illustrative design, not a documented claim about any particular company or a measured result. / 说明性设计，不代表某企业真实内部流程或已验证结果。

[English](#english) · [中文](#中文) · [Home](../README.md) · [主页](../README.zh-CN.md)

## English

**Task.** Build a complex enterprise evidence-based question-answering workflow. The goal is correct, traceable answers under access and cost constraints, not a predetermined number of agents.

**Explore real work.** Search documented case management, quality assurance, exception management, investigative verification and organizational information processing. Inspect procedure manuals, standards, engineering blogs and incident reviews. Compare actual decision points, handoffs, escalation conditions and required information; distinguish regulatory duties and human coordination constraints from task-essential functions. These are research directions, not claims about actual organizations.

**Reconstruct the lifecycle.** Receive a question → determine required information and authorization → retrieve permitted evidence → resolve dependencies and gaps → synthesize supported claims → handle unresolved conflicts. In particular, do not blindly copy a human manager, reviewer or approval role as an LLM agent.

| Responsibility | Candidate implementation | Reason |
| --- | --- | --- |
| Access checks and query limits | Deterministic service | Enforce known permissions and budgets independently of model output |
| Question and gap interpretation | LLM | Requires contextual semantic interpretation |
| Evidence IDs, provenance, dependency state | Structured store and program | Preserve information and enable auditing without repeated summarization |
| Bounded relevance scoring | Validated model or retrieval tool | Avoid unnecessary general-purpose calls if quality holds |
| Conflict resolution | LLM with original evidence, then escalation if unresolved | A semantic judgment needs sufficient context and may still be wrong |
| Final response | LLM with authorized sources | Ground synthesis; code checks citation identifiers and permissions, not semantic truth |

**Compare designs.** Existing pipeline vs. consolidated semantic stages with program-managed state vs. selective independent verification on high-risk cases. Define the inputs and outputs of each stage, what information is lost on handoff, who can change state, and how to recover. A recorded LLM decision is explicit but is not automatically correct. Deterministic constraints guarantee only the properties they actually check.

**Validation.** Replay matched requests and trace missing or conflicting evidence, access violations, incorrect state commitments, answer quality and latency. Determine whether errors come from the model or the workflow. If extra verification repeats the same errors or adds cost without benefit, remove or redesign it. Engineering value does not require novelty.

## 中文

**任务。** 设计复杂的企业证据问答工作流。真正目标是在权限与成本约束下生成正确、可追溯的回答，而不是预先规定 Agent 数量。

**研究真实工作。** 搜索案例管理、质量保证、例外管理、调查核查及组织信息处理等领域，阅读实际流程手册、标准、企业工程博客和事故复盘。对比真实决策点、信息交接、升级条件与所需信息；区分法律监管、人类沟通成本与任务不可缺少的功能。这些是待研究路线，不是对某家企业内部流程的断言。

**重构任务流程。** 受理问题 → 确定信息需求与权限 → 获取许可范围内的证据 → 解决依赖及缺口 → 综合证据支持的主张 → 处理无法消解的矛盾。不要把现实中的每个主管、审核员或审批角色直接对应为一个 LLM Agent。

| 职责 | 候选实现 | 理由 |
| --- | --- | --- |
| 权限与查询限制 | 确定性服务 | 独立于模型输出执行已定义的权限和预算 |
| 问题和缺口理解 | LLM | 需要语境相关的语义判断 |
| 证据 ID、来源与依赖状态 | 程序和结构化存储 | 保留信息，避免重复摘要，支持追溯 |
| 边界明确的相关性打分 | 经验证的小模型或检索工具 | 在质量满足需求时避免通用模型调用 |
| 冲突判断 | LLM 读取原始证据，无法解决时升级 | 语义判断需要完整信息，仍可能出错 |
| 答案生成 | LLM 结合授权来源 | 程序检查引用 ID 和权限，不等于验证语义正确性 |

**对比方案。** 原流程、合并语义节点并由程序维护状态的流程、仅对高风险情况独立验证的流程。明确节点输入输出、交接时的信息丢失、状态修改权限及失败恢复。记录 LLM 判断可以使其显式和可追溯，但不自动意味着正确；确定性约束只能保证其实际检查的属性。

**验证。** 重放相同任务，对比证据缺失、冲突、权限违规、状态错误承诺、答案质量和延迟，区分模型能力与流程设计造成的错误。若额外验证重复相同错误或无法抵消额外成本，应移除或重构。工程价值不要求一定具备学术原创性。
