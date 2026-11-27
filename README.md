# CrossDomain ResearchForge

面向计算机科学及相关领域的跨学科科研 skill 组合：从领域发展或具体问题出发，发现问题、寻找其他领域的机制、设计迁移方案并检验研究价值。适用于机器学习、人工智能、系统、软件工程、安全、HCI 等；不局限于 LLM 或 Agent。

## Skills

| Skill | 用途 |
| --- | --- |
| `crossdomain-research` | 协调跨领域研究；根据起点按需选择阶段 |
| `crossdomain-problem-discovery` | 梳理领域、发现问题并抽象问题结构 |
| `crossdomain-mechanism-search` | 跨领域广搜和深挖机制 |
| `crossdomain-transfer-design` | 将机制转成可执行的技术方案 |
| `crossdomain-research-audit` | 查找相近工作、审查研究价值和设计验证 |

既可从一个领域开始，也可从一个具体问题或已有方案开始。各阶段可以单独使用；协调入口按需读取同级 skill。研究结论依赖实际资料、搜索工具与实验，skill 本身不会自动执行实验，也不能保证原创性。

## 安装

下载或克隆本仓库，把 `skills/` 下需要的 skill 文件夹复制到支持 `SKILL.md` 的工具所使用的 skills 目录。使用协调入口时，建议复制全部五个文件夹，以保持同级引用有效。无需安装 Python 包或运行服务。

Codex 用户级目录示例，PowerShell：

```powershell
git clone https://github.com/Aijinw/CrossDomain-ResearchForge.git
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
Copy-Item -Recurse CrossDomain-ResearchForge/skills/* "$HOME/.agents/skills/"
```

如目标目录已有同名文件夹，先检查并自行决定是否替换。不同产品的安装位置及加载方式可能不同；请参照对应产品文档。安装后可能需要重启或刷新会话。

## 使用示例

- “使用 crossdomain-research，梳理联邦学习的发展，寻找有证据支持的问题，再从其他领域寻找机制。”
- “使用 crossdomain-mechanism-search，围绕分布式系统中的故障检测问题寻找跨领域机制。”
- “使用 crossdomain-research-audit，检查这个机制与已有研究的区别，并设计最小验证实验。”

研究时应区分资料支持的事实、推断和未验证假设，标注来源与检索范围。没有检索结果不等于不存在先行工作。

## 来源

本项目参考用户提供的 ResearchForge v0.1.0 的研究阶段划分和跨领域机制迁移思路，并为独立使用重新组织。原项目的 MIT 许可及版权声明保存在 [NOTICE](NOTICE)。
