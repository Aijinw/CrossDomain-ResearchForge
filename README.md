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

每个目录的 `SKILL.md` 可供 Codex 和 Claude Code 使用。各 skill 可以单独安装；协调 skill 独立安装时也能工作，安装全部五个可获得更详细的阶段指导。

## 安装

先克隆仓库并进入目录（需要 Git 和 Python 3）：

```bash
git clone https://github.com/Aijinw/CrossDomain-ResearchForge.git
cd CrossDomain-ResearchForge
```

安装到用户级目录：

```bash
python scripts/install.py --target codex --scope user
python scripts/install.py --target claude --scope user
# 或同时安装两者：
python scripts/install.py --target both --scope user
```

Codex 使用 `~/.agents/skills/`，Claude Code 使用 `~/.claude/skills/`。只安装到指定项目时：

```bash
python scripts/install.py --target both --scope project --dest /path/to/project
```

项目目录分别为 `.agents/skills/` 和 `.claude/skills/`。Windows 可将 `--dest` 的路径写成 `"C:/path/to/project"`。只安装某个 skill 时，添加 `--skill crossdomain-research`；可重复指定该参数。默认跳过已存在目录；需要更新时请先检查并备份，再明确使用 `--force`。也可手动复制 `skills/` 下的文件夹到上述目录。安装后建议新开会话。

## 使用示例

Codex 中输入 `$crossdomain-research`，Claude Code 中输入 `/crossdomain-research`，再描述任务。也可用同样方式调用其他 skill。

- “使用 crossdomain-research，梳理联邦学习的发展，寻找有证据支持的问题，再从其他领域寻找机制。”
- “使用 crossdomain-mechanism-search，围绕分布式系统中的故障检测问题寻找跨领域机制。”
- “使用 crossdomain-research-audit，检查这个机制与已有研究的区别，并设计最小验证实验。”

研究时应区分资料支持的事实、推断和未验证假设，标注来源与检索范围。没有检索结果不等于不存在先行工作。

## 来源

本项目参考用户提供的 ResearchForge v0.1.0 的研究阶段划分和跨领域机制迁移思路，并为独立使用重新组织。原项目的 MIT 许可及版权声明保存在 [NOTICE](NOTICE)。
