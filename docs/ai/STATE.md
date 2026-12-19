# 当前状态

> 基项目维护快照；派生项目首次初始化后由 Agent 根据真实项目重写。

- 最近验证：2026-12-19
- 模板版本：`1.0.1`
- 当前阶段：基项目已发布并启用 GitHub Template；origin 保护可防止基项目自身被误初始化
- 基础能力：实时交接、自动检查点、上下文审计、统一验证入口、首次自举、CI、可选部署、Dependabot、每周模板同步

## 已知限制

- 技术栈自动识别只覆盖常见文件。
- 持续部署必须在真实部署目标确定后配置命令和凭据。
- 跨模型迁移的是可执行项目状态，不是私有聊天原文。
- 直接 clone 基项目作为新项目时，需要显式传入 `--allow-base-clone`。

## 下一步

1. 新项目通过 GitHub **Use this template** 创建，首次由 Agent 运行 `scripts/bootstrap_project.py`。
2. 派生项目按实际技术栈完善 `scripts/verify.py`、`scripts/deploy.py` 和架构文档。
3. 基项目维护者直接修改模板文件并提升 `.painless-template.json` 版本。
