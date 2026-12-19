# 验证与运行

当前仓库是基项目模板本身，直接运行 `scripts/verify.py`；不要在基项目仓库运行 bootstrap。

## 通用入口

```powershell
python scripts/audit_context.py --strict
python scripts/handoff.py check
python scripts/verify.py
```

`scripts/verify.py` 是项目统一验证入口。技术栈确定后，Agent 应把测试、语法检查、静态检查和构建命令加入其中；GitHub Actions 会直接运行同一脚本。

## 派生项目自举

```powershell
python scripts/bootstrap_project.py
```

该命令只用于通过 **Use this template** 创建的派生项目，做首轮文件识别和文档初始化。直接 clone 基项目并把它作为新项目时，显式使用 `--allow-base-clone`。完成以后必须阅读真实代码、更新检测结果并记录实际可运行命令。

## 跨设备接续

目标设备只需要：

```powershell
git pull
```

然后打开任意 Agent。根入口会要求它读取 `docs/ai/HANDOFF.md`。

任务结束前：

```powershell
python scripts/handoff.py check
python scripts/verify.py
python scripts/handoff.py checkpoint --message "handoff: 简要说明" --push
```

`checkpoint` 会暂存全部非忽略改动。存在无关改动、疑似秘密文件、未配置上游或推送失败时会停止。

## 持续部署

- 在 GitHub 仓库变量中设置 `DEPLOY_COMMAND`，或由 Agent 按真实部署目标更新 `scripts/deploy.py`。
- 需要凭据时，由 Agent 在 `.github/workflows/deploy.yml` 中显式映射 GitHub Secrets。
- 未配置部署命令时，工作流安全跳过，不会误操作外部环境。

## 自动模板同步

```powershell
python scripts/sync_template.py --check
python scripts/sync_template.py
```

同步范围由 `.painless-template.json` 的 `managed_files` 决定。项目专属文档、业务代码、`scripts/verify.py` 和部署逻辑不会被覆盖。

## 新项目需要补充

- 实际依赖安装方式。
- 单元测试、集成测试、静态检查和构建命令。
- 浏览器、桌面、容器或移动端的冒烟方式。
- 部署环境、凭据名称、回滚方式和验证地址。
