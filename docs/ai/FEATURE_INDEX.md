# 功能定位索引

> 用任务关键词定位实现文件和测试。记录符号名，不记录容易漂移的行号。

| 任务 | 实现 | 主要测试 |
| --- | --- | --- |
| 项目自举与模板初始化 | `scripts/bootstrap_project.py`、`.painless-template.json` | 初始化后运行 `scripts/verify.py` |
| 基项目防误初始化 | `normalize_remote`、`is_base_template_origin`、`--allow-base-clone` | 基项目自身运行 bootstrap 应返回 2 |
| 实时交接与自动检查点 | `scripts/handoff.py`、`docs/ai/HANDOFF.md` | `python scripts/handoff.py check` |
| 上下文体积与链接审计 | `scripts/audit_context.py` | `python scripts/audit_context.py --strict` |
| 统一验证入口 | `scripts/verify.py`、`.github/workflows/verify.yml` | GitHub Actions 与本地运行 |
| 持续部署入口 | `scripts/deploy.py`、`.github/workflows/deploy.yml` | 配置 `DEPLOY_COMMAND` 后验证 |
| 自动依赖更新 | `.github/dependabot.yml` | GitHub Actions 更新 PR |

## 使用方式

```powershell
rg -n "函数名、类名、路由或组件名" .
```

派生项目初始化后，Agent 应把真实业务功能逐行加入本表，并删除不再适用的模板说明。基项目维护时保留这些模板维护入口。
