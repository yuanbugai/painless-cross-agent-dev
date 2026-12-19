# AGENTS.md — 无痛跨设备跨 Agent 跨模型开发基项目

> 所有 Agent 首先读取本文件。本文件是常驻入口，保持精简；详细内容按任务按需读取。

## 项目

本仓库是跨电脑、跨 Agent、跨模型持续开发的基项目。代码、任务状态、关键决策、验证结果和下一步全部保存在仓库中，不依赖聊天记录、某个模型或某台电脑的本地记忆。

仓库角色按以下规则判断：

- `git remote get-url origin` 指向 `yuanbugai/painless-cross-agent-dev`：当前是基项目本身，不要运行 bootstrap，直接维护模板、脚本和文档。
- `.painless-template.json` 的 `bootstrap_state` 为 `template` 且 origin 指向其他仓库：当前是从模板创建的新项目。第一个 Agent 必须先运行：

```powershell
python scripts\bootstrap_project.py
```

随后阅读实际代码，替换模板化的项目文档，再开始功能开发。直接 clone 基项目并把它当作新项目时，显式运行 `python scripts\bootstrap_project.py --allow-base-clone`。

## 强制接续协议

1. 开始任何任务前先读 `docs/ai/HANDOFF.md`，只再读取与当前任务相关的架构、功能索引或验证章节。
2. 新模板项目先完成初始化；基项目本身不要初始化；不要把基项目说明当成派生项目的业务架构。
3. 修改代码并运行与改动匹配的测试，再运行 `python scripts\verify.py`。
4. 任务结束前替换 `HANDOFF.md` 的过期内容并运行 `python scripts\handoff.py check`。
5. 本模板明确授权自动检查点：验证通过、工作区只包含当前任务改动且未发现敏感路径时，运行：

```powershell
python scripts\handoff.py checkpoint --message "handoff: <摘要>" --push
```

存在无关改动、敏感文件、未配置远程或推送失败时不要强行提交，必须在结果中说明原因。

## 硬约束

1. 不提交访问令牌、`.env`、密钥、个人持仓、日志、数据库临时文件、构建产物或无关用户改动。
2. 不依赖某个模型或 Agent 的私有记忆；所有可续接事实必须进入仓库。
3. 不把会话原文追加到 `AGENTS.md`；实时任务写入 `HANDOFF.md`，稳定事实写入架构或功能索引，历史写入 `CHANGELOG.md`。
4. 先用 `rg`、符号名和功能索引定位代码，避免整文件加载大型生成文件或归档。
5. 不声称运行了未执行的检查。测试依赖必须随干净克隆可用。
6. 项目技术栈确定后，更新 `scripts/verify.py`、`scripts/deploy.py` 和对应 CI/CD 配置。
7. 根入口保持在 6 KB 以内，工具专用入口保持在 4 KB 以内。
8. `.painless-template.json` 的 `managed_files` 由模板同步维护，不要在其中加入项目专属逻辑；项目逻辑放入其他文件。

初始化后的项目可在任务开始时运行 `python scripts/sync_template.py`，获取最新通用入口和交接脚本。基项目会通过定时工作流自动执行同一同步。

## 按需读取

| 何时读取 | 文件 |
| --- | --- |
| 每次开始或接续任务 | [实时交接](docs/ai/HANDOFF.md) |
| 定位功能、模块、符号和测试 | [功能索引](docs/ai/FEATURE_INDEX.md) |
| 跨模块设计、接口或数据流 | [架构](docs/ai/ARCHITECTURE.md) |
| 测试、运行、构建、发布 | [验证](docs/ai/VERIFY.md) |
| 项目当前健康状态 | [当前状态](docs/ai/STATE.md) |
| 已完成历史 | [更新日志](CHANGELOG.md) |

不要默认读取 `docs/archive/`、历史对话、数据库或运行日志。

## 完成标准

- 代码与测试完成，验证结果真实。
- `HANDOFF.md` 能让下一位 Agent 不依赖本会话继续执行。
- 需要长期保留的架构、功能索引或状态已更新。
- 工作区满足自动 checkpoint 条件时已提交并推送；否则明确说明未提交原因。
