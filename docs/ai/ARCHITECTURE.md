# 基项目架构

> 本仓库是基项目模板本身。派生项目首次初始化后，由 Agent 根据真实代码把本文件重写为项目架构。

## 基项目组成

- 根入口：`AGENTS.md`，以及 Claude、Gemini、Cursor、Copilot、Cline、Roo、Windsurf、Continue、Aider、Junie 的薄入口。
- 分层上下文：`docs/ai/ARCHITECTURE.md`、`FEATURE_INDEX.md`、`VERIFY.md`、`HANDOFF.md`、`STATE.md`。
- 自动化脚本：`handoff.py` 负责实时交接与 checkpoint，`audit_context.py` 审计上下文，`bootstrap_project.py` 初始化派生项目，`verify.py` 是本地与 CI 共用验证入口，`deploy.py` 是可选部署入口，`sync_template.py` 同步托管文件。
- 持续集成：GitHub Actions 运行验证、可选部署和每周模板同步；Dependabot 更新 Actions 版本。

## 角色边界

- 基项目仓库直接维护模板，不运行 bootstrap。
- 通过 GitHub **Use this template** 创建的仓库在首次打开时运行 bootstrap。
- 派生项目的业务架构、数据流、接口、持久化和跨模块约束由首次初始化后的 Agent 写入本文件。

不要在多个 Agent 入口重复本文件内容。
