# 当前工作交接

> 这是跨电脑、跨 Agent 的实时工作记忆。开始任务前先读，结束任务前替换过期内容，不要追加聊天流水账。

<!-- HANDOFF_META_START -->
- 更新时间: 2026-12-19T07:31:34Z
- 分支: `main`
- 基线提交: `d096dde03a8a`
- 快照包含变更: `.painless-template.json`, `AGENTS.md`, `CHANGELOG.md`, `README.md`, `docs/ai/ARCHITECTURE.md`, `docs/ai/FEATURE_INDEX.md`, `docs/ai/HANDOFF.md`, `docs/ai/STATE.md`, `docs/ai/VERIFY.md`, `scripts/bootstrap_project.py`
<!-- HANDOFF_META_END -->

## 当前目标

维护可复用的无痛跨设备开发基项目，并修复基项目自身被误当作派生项目执行 bootstrap 的风险。

## 当前状态

基项目已发布并标记为 GitHub Template。版本 `1.0.1` 增加了基项目 origin 保护；派生项目仍可自动初始化、验证、checkpoint 和同步模板。

## 用户意图与约束

- 新项目从模板创建后，换设备只需要 `git pull`，不需要手动配置 Agent。
- 基项目本身用于维护模板，不能被自举脚本改造成业务项目。
- 所有可续接事实必须进入仓库，不依赖模型私有记忆。
- 不提交秘密、个人数据、日志和无关改动。

## 已完成

- 基项目包含各 Agent 薄入口、分层上下文、实时交接、自动 checkpoint、上下文审计、首次自举、统一验证、可选持续部署、Dependabot 和每周模板同步。
- `bootstrap_project.py` 会检测 origin 是否为 `yuanbugai/painless-cross-agent-dev`；基项目自身运行 bootstrap 时拒绝执行。
- 直接 clone 基项目作为新项目时可用 `--allow-base-clone` 显式允许，并在初始化后把 `repository_role` 写为 `project`。
- 根规则、README、状态和更新日志已明确区分基项目维护与派生项目初始化。

## 关键决策

- 基项目与派生项目通过 origin 和 `.painless-template.json` 的 `repository_role` 区分。
- 通过 GitHub **Use this template** 创建的新项目首次自动 bootstrap；直接 clone 基项目作为新项目时需要显式逃生参数。
- Git 分支是跨设备传输边界；`HANDOFF.md` 保存当前任务，`STATE.md` 保存快照，`CHANGELOG.md` 保存历史。
- 自动模板同步只更新 `managed_files` 中的通用托管文件，不覆盖项目专属逻辑。

## 工作区变更

本检查点更新模板版本、根规则、自举保护、README、状态、更新日志和实时交接；精确文件列表由 `snapshot` 自动写入上方元数据。

## 验证结果

- `scripts/verify.py`：上下文审计与交接检查通过。
- 基项目自身运行 `scripts/bootstrap_project.py`：按预期拒绝执行。
- 非基项目 origin 的全新 clone：首次 bootstrap 成功，验证通过。
- 托管文件被修改后运行 `scripts/sync_template.py`：可自动恢复，`--check` 返回最新。
- GitHub Actions：`Verify`、`Deploy`、`Template Sync` 均通过。

## 下一步

1. 新项目在 GitHub 点击 **Use this template** 创建。
2. 第一个 Agent 运行 `python scripts/bootstrap_project.py`，再根据真实代码完善文档与验证命令。
3. 基项目维护者直接修改模板并提升 `.painless-template.json` 版本。
4. 已有项目使用 `$cross-computer-dev` Skill 做一次迁移后，日常只需 `git pull`。

## 风险与待确认

- 自动技术栈识别只能发现常见文件，不能替代 Agent 阅读真实代码。
- 若项目没有测试或部署目标，必须明确记录，不要虚构命令。
- 持续部署需要项目确定部署目标后配置 `DEPLOY_COMMAND` 或项目专属部署脚本。
- 直接 clone 基项目作为新项目时，必须显式传入 `--allow-base-clone`。
