# Quick start / 快速开始

Requires Git (for cloning), Python 3 and a compatible agent client. The installer copies the complete skill directories, including their references. For research tasks, enable search and source-reading tools; for code inspection or experiments, provide the relevant repository and runtime.

```bash
git clone https://github.com/Aijinw/CrossDomain-ResearchForge.git
cd CrossDomain-ResearchForge
python scripts/install.py --target both --scope user
```

Use `--target codex` or `--target claude` to install only one client. User paths: `~/.agents/skills/` and `~/.claude/skills/` respectively. Project-local installation:

```bash
python scripts/install.py --target both --scope project --dest /path/to/project
```

Windows: quote paths, e.g. `--dest "C:/work/project"`. Select one or more skills with repeated `--skill NAME`. Default behavior skips existing directories; back up before using `--force` (replaces existing skill directories). Restart or open a fresh client session and check the available skills. Invoke `$crossdomain-research` in Codex or `/crossdomain-research` in Claude Code when supported by the client; otherwise ask explicitly to use the skill. Client-specific discovery has not been tested here.

The coordinator works independently, but installing all five provides the fuller playbooks. For deep research, request coverage boundaries, inspected source links, rejected mechanisms and a test plan. If tools are unavailable, ask for a clearly labeled research plan instead of invented results.

[English home](../README.md) · [中文首页](../README.zh-CN.md)
