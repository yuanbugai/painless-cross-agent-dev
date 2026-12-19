# 当前工作交接

> 这是跨电脑、跨 Agent 的实时工作记忆。开始任务前先读，结束任务前替换过期内容，不要追加聊天流水账。

<!-- HANDOFF_META_START -->
- 更新时间: 2026-12-19T07:19:29Z
- 分支: `HEAD`
- 基线提交: `unborn`
- 快照包含变更: `.clinerules`, `.continue/rules/00-project.md`, `.cursor/rules/00-project.mdc`, `.cursorrules`, `.gitattributes`, `.github/copilot-instructions.md`, `.github/dependabot.yml`, `.github/workflows/deploy.yml`, `.github/workflows/verify.yml`, `.gitignore`, `.junie/guidelines.md`, `.painless-template.json`, `.roo/rules/00-project.md`, `.windsurfrules`, `AGENTS.md`, `AGENT_START.md`, `CHANGELOG.md`, `CLAUDE.md`, `CONVENTIONS.md`, `GEMINI.md` 等 32 个文件
<!-- HANDOFF_META_END -->

## 当前目标

将当前仓库初始化为可独立开发的业务项目，并建立准确的项目架构、功能定位和验证方式。

## 当前状态

当前是从基项目创建的新仓库，等待第一个 Agent 运行 `scripts/bootstrap_project.py` 并阅读实际代码完成初始化。

## 用户意图与约束

- 换设备后只需要拉取仓库，不需要手动解释项目。
- 所有可续接事实必须进入仓库，不依赖模型私有记忆。
- 不提交秘密、个人数据和无关改动。
- 初始化完成前不要直接开始业务功能开发。

## 已完成

- 基项目已包含统一入口、实时交接、自动检查点、上下文审计、CI 和部署扩展点。

## 关键决策

- Git 分支是跨设备传输边界。
- `HANDOFF.md` 保存当前任务，`STATE.md` 保存项目健康状态，`CHANGELOG.md` 保存历史。
- 自动 checkpoint 仅在验证通过且工作区只有当前任务改动时执行。

## 工作区变更

当前为模板初始状态；首次初始化后应替换为实际项目变更。

## 验证结果

基项目自身已通过上下文审计和脚本验证；新项目初始化后仍需运行实际技术栈检查。

## 下一步

1. 运行 `python scripts/bootstrap_project.py`。
2. 检查代码目录、依赖清单、入口和测试。
3. 用真实项目事实替换模板化的架构、功能索引、验证和状态文档。
4. 开始用户要求的首个开发任务。

## 风险与待确认

- 自动技术栈识别只能发现常见文件，不能替代 Agent 阅读真实代码。
- 若项目没有测试或部署目标，必须明确记录，不要虚构命令。
