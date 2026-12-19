# 无痛跨设备跨 Agent 跨模型开发基项目

一个不依赖特定 AI 厂商或聊天线程的 GitHub Template 基项目。任何设备拉取后，Codex、Claude Code、Gemini CLI、Cursor、GitHub Copilot、Cline、Roo Code、Windsurf、Continue、Aider、Junie 等 Agent 都会通过仓库入口读取同一份实时工作状态。

## 核心能力

- **零安装接续**：项目自带规则、交接协议和脚本，目标设备不需要安装全局 Skill。
- **实时工作记忆**：`docs/ai/HANDOFF.md` 保存当前目标、约束、决策、改动、验证和下一步。
- **自动检查点**：任务验证通过后，Agent 自动提交并推送，另一台设备只需 `git pull`。
- **跨 Agent**：各工具只保留短入口，统一回到 `AGENTS.md` 和按需文档。
- **上下文审计**：自动检查入口体积、必需文档和失效本地链接。
- **持续集成**：GitHub Actions 在每次推送和 PR 时运行 `scripts/verify.py`。
- **持续部署入口**：配置 `DEPLOY_COMMAND` 或项目部署脚本后，主分支更新会自动部署。
- **持续更新**：Dependabot 自动更新 GitHub Actions，项目可按技术栈继续添加生态配置。
- **自动模板同步**：派生项目每周自动同步基项目的通用入口、交接脚本和上下文审计脚本；项目专属文件不会被覆盖。
- **新项目自举**：`scripts/bootstrap_project.py` 识别技术栈并生成首轮项目文档。

## 使用方式

1. 在 GitHub 仓库页面点击 **Use this template**；若直接 clone 基项目作为新项目，见下方说明。
2. 打开任意 Agent，它会读取项目入口。
3. 首次使用时 Agent 自动运行 `scripts/bootstrap_project.py`，根据实际代码初始化文档。
4. 之后每次任务由 Agent 更新实时交接、验证、提交并推送。
5. 其他设备只需执行 `git pull` 并打开项目。

基项目仓库本身用于维护模板，不运行 bootstrap。直接 clone 基项目并把它当作新项目时，首次显式运行 `python scripts/bootstrap_project.py --allow-base-clone`；通过 **Use this template** 创建的仓库不需要这个参数。

## 跨设备流程

```text
本电脑 Agent 完成任务
  → 更新 HANDOFF
  → 运行 verify
  → 自动 checkpoint、commit、push
  → 其他设备 git pull
  → 任意 Agent 自动读取 HANDOFF 并继续
```

不同厂商无法交换私有聊天线程，因此迁移的是可执行项目状态，而不是模型内部会话。项目代码、任务目标、约束、决策、验证结果和下一步均保存在 Git 中。

## Agent 入口

| Agent/工具 | 自动入口 |
| --- | --- |
| Codex、Amp、OpenCode 等支持 `AGENTS.md` 的工具 | `AGENTS.md` |
| Claude Code | `CLAUDE.md` |
| Gemini CLI | `GEMINI.md` |
| Qwen Code | `QWEN.md` |
| Cursor | `.cursor/rules/00-project.mdc`、`.cursorrules` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Cline | `.clinerules` |
| Roo Code | `.roo/rules/00-project.md` |
| Windsurf | `.windsurfrules` |
| Continue | `.continue/rules/00-project.md` |
| Aider | `CONVENTIONS.md` |
| JetBrains Junie | `.junie/guidelines.md` |
| 其他工具 | 手动读取 `AGENT_START.md` 或 `AGENTS.md` |

## 持续部署

`deploy.yml` 在主分支推送后运行 `scripts/deploy.py`。默认不执行操作；设置仓库变量 `DEPLOY_COMMAND` 后执行对应命令，或由 Agent 按项目目标改写部署脚本并配置所需 Secrets。

## 自动模板更新

`.painless-template.json` 的 `managed_files` 列出基项目负责维护的通用文件。派生项目中的 `template-sync.yml` 每周运行 `scripts/sync_template.py`，有更新时自动提交并推送。项目架构、功能索引、业务代码、验证命令和部署脚本不在托管列表中，不会被覆盖。

## 安全边界

- `.gitignore` 默认排除环境文件、日志、虚拟环境和构建目录。
- `handoff.py` 在 checkpoint 前拒绝常见敏感文件名。
- 自动检查点不会绕过无关改动、远程不可用或推送失败；遇到这些情况会停止并要求报告。
- 自动提交不等于自动泄露，秘密和个人运行数据仍不得进入 Git。

## 版本

模板版本记录在 `.painless-template.json`，变更见 [CHANGELOG.md](CHANGELOG.md)。
