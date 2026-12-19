#!/usr/bin/env python3
"""Initialize project-specific context after creating a repository from the template."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER = ROOT / ".painless-template.json"
BASE_REPOSITORY = "yuanbugai/painless-cross-agent-dev"
SKIP_DIRS = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "dist",
    "build",
    "coverage",
    "__pycache__",
    ".next",
    ".idea",
    ".vscode",
    "docs",
    "scripts",
}
STACK_SUFFIXES = {
    ".py": "Python",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".go": "Go",
    ".rs": "Rust",
    ".java": "Java",
    ".cs": "C#",
    ".rb": "Ruby",
    ".php": "PHP",
    ".swift": "Swift",
    ".kt": "Kotlin",
    ".c": "C",
    ".h": "C/C++",
    ".cpp": "C++",
    ".hpp": "C++",
    ".sh": "Shell",
}
MANIFESTS = (
    "package.json",
    "pyproject.toml",
    "requirements.txt",
    "Pipfile",
    "go.mod",
    "Cargo.toml",
    "pom.xml",
    "build.gradle",
    "build.gradle.kts",
    "composer.json",
    "Gemfile",
    "Dockerfile",
    "docker-compose.yml",
    "compose.yml",
)


def git_remote() -> str:
    result = subprocess.run(
        ["git", "-C", str(ROOT), "remote", "get-url", "origin"],
        check=False,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip() if result.returncode == 0 else ""


def normalize_remote(url: str) -> str:
    value = url.strip().rstrip("/")
    if value.lower().endswith(".git"):
        value = value[:-4]
    lower = value.lower()
    for prefix in (
        "https://github.com/",
        "http://github.com/",
        "ssh://git@github.com/",
        "git@github.com:",
    ):
        if lower.startswith(prefix):
            return lower[len(prefix) :]
    return lower


def is_base_template_origin() -> bool:
    return normalize_remote(git_remote()) == BASE_REPOSITORY.lower()


def scan_project() -> dict:
    stack_counts: Counter[str] = Counter()
    source_files: list[str] = []
    tests: list[str] = []
    source_count = 0
    test_count = 0
    top_dirs = sorted(
        path.name
        for path in ROOT.iterdir()
        if path.is_dir() and path.name not in SKIP_DIRS and not path.name.startswith(".")
    )
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        stack = STACK_SUFFIXES.get(path.suffix.lower())
        if stack:
            stack_counts[stack] += 1
            source_count += 1
            if len(source_files) < 80:
                source_files.append(relative.as_posix())
        lower = path.name.lower()
        if (
            any(part.lower() in {"tests", "test", "__tests__"} for part in relative.parts)
            or lower.startswith("test_")
            or ".test." in lower
            or ".spec." in lower
        ):
            test_count += 1
            if len(tests) < 80:
                tests.append(relative.as_posix())
    manifests = [name for name in MANIFESTS if (ROOT / name).is_file()]
    return {
        "stacks": [name for name, _count in stack_counts.most_common()],
        "stack_counts": dict(stack_counts),
        "source_files": source_files,
        "source_count": source_count,
        "tests": sorted(tests)[:80],
        "test_count": test_count,
        "top_dirs": top_dirs,
        "manifests": manifests,
    }


def markdown_list(items: list[str], empty: str = "未检测到") -> str:
    return "\n".join(f"- `{item}`" for item in items) if items else f"- {empty}"


def handoff_text(project: str, info: dict, initialized_at: str) -> str:
    stacks = "、".join(info["stacks"]) or "尚未识别"
    manifests = "、".join(info["manifests"]) or "无"
    return f"""# 当前工作交接

> 这是跨电脑、跨 Agent 的实时工作记忆。开始任务前先读，结束任务前替换过期内容，不要追加聊天流水账。

<!-- HANDOFF_META_START -->
<!-- HANDOFF_META_END -->

## 当前目标

完成 `{project}` 的首次项目上下文初始化，并开始用户要求的首个开发任务。

## 当前状态

已完成自动技术栈扫描，等待 Agent 阅读真实入口、核心模块和测试后细化文档。

## 用户意图与约束

- 所有可续接事实进入仓库，不依赖模型私有记忆。
- 不提交秘密、个人数据和无关改动。
- 验证通过且工作区只包含当前任务改动时自动 checkpoint 并推送。

## 已完成

- 已于 {initialized_at} 从无痛跨设备开发模板初始化。
- 已识别技术栈：{stacks}。
- 已识别依赖清单：{manifests}。

## 关键决策

- Git 分支是跨设备传输边界。
- `HANDOFF.md` 保存当前任务，`STATE.md` 保存项目状态，`CHANGELOG.md` 保存历史。
- `scripts/verify.py` 是本地与 CI 共用的验证入口。

## 工作区变更

首次初始化生成了项目文档并更新 `.painless-template.json`。

## 验证结果

自动扫描已完成；实际测试、构建和部署命令尚未由 Agent 验证。

## 下一步

1. 阅读 README、依赖清单、主要入口和测试。
2. 用真实项目事实完善 `ARCHITECTURE.md`、`FEATURE_INDEX.md`、`VERIFY.md` 和 `STATE.md`。
3. 把真实测试、检查和构建命令加入 `scripts/verify.py`。
4. 在用户给出目标后开始首个开发任务。

## 风险与待确认

- 自动识别可能漏掉非标准目录或自定义构建流程。
- 部署目标和凭据尚未配置，持续部署当前安全跳过。
"""


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", help="Project name; defaults to the repository directory.")
    parser.add_argument("--description", default="", help="Short project description.")
    parser.add_argument("--force", action="store_true", help="Reinitialize an initialized repository.")
    parser.add_argument(
        "--allow-base-clone",
        action="store_true",
        help="Allow a direct clone of the base template to be initialized as a new project.",
    )
    args = parser.parse_args()

    if is_base_template_origin() and not args.allow_base_clone:
        print(
            "Base template repository detected; refusing to initialize the template itself. "
            "Use GitHub 'Use this template' for a new repository, or pass "
            "--allow-base-clone if this clone is intentionally a new project.",
            file=sys.stderr,
        )
        return 2

    if not MARKER.is_file():
        print(f"Template marker not found: {MARKER}", file=sys.stderr)
        return 1
    marker = json.loads(MARKER.read_text(encoding="utf-8"))
    if marker.get("bootstrap_state") == "initialized" and not args.force:
        print("Project is already initialized. Use --force only to regenerate baseline docs.")
        return 1

    project = args.name or ROOT.name
    info = scan_project()
    stamp = (
        datetime.now(timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )
    stacks = "、".join(info["stacks"]) or "尚未识别"
    manifests = "、".join(info["manifests"]) or "无"
    top_dirs = "、".join(info["top_dirs"]) or "无"
    description = args.description or f"{project} 项目"

    write(
        ROOT / "docs" / "ai" / "ARCHITECTURE.md",
        f"""# {project} 架构

> 本文件由首次初始化生成，Agent 必须阅读真实代码后完善。

## 检测结果

- 技术栈：{stacks}
- 依赖清单：{manifests}
- 顶层目录：{top_dirs}
- 远程仓库：{git_remote() or "未配置"}

## 主要源码文件

{markdown_list(info["source_files"])}

## 运行入口

待 Agent 根据真实代码确认并补充。

## 数据流与模块边界

待 Agent 根据真实入口、核心模块和接口补充。

## 跨模块约束

- 所有事实必须来自代码、测试或用户明确要求。
- 不把模板说明当作业务架构。
""",
    )
    write(
        ROOT / "docs" / "ai" / "FEATURE_INDEX.md",
        f"""# {project} 功能定位索引

> 先按任务关键词定位，再用符号名搜索。Agent 必须把真实业务功能加入此表。

| 任务 | 实现 | 主要测试 |
| --- | --- | --- |
| 项目自举 | `scripts/bootstrap_project.py` | `scripts/verify.py` |
| 实时交接与检查点 | `scripts/handoff.py` | `python scripts/handoff.py check` |
| 上下文审计 | `scripts/audit_context.py` | `python scripts/audit_context.py --strict` |

## 已检测源码

{markdown_list(info["source_files"])}

## 已检测测试

{markdown_list(info["tests"])}
""",
    )
    write(
        ROOT / "docs" / "ai" / "VERIFY.md",
        f"""# {project} 验证与运行

## 通用检查

```powershell
python scripts/audit_context.py --strict
python scripts/handoff.py check
python scripts/verify.py
```

## 检测结果

- 技术栈：{stacks}
- 依赖清单：{manifests}
- 测试候选：{len(info["tests"])} 个

## Agent 需要补充

- 依赖安装命令。
- 单元测试、集成测试、静态检查和构建命令。
- 浏览器、容器、桌面或移动端冒烟方式。
- 部署命令、凭据名称、验证地址和回滚方式。

在真实命令验证前，不要写入“已通过”。
""",
    )
    write(
        ROOT / "docs" / "ai" / "STATE.md",
        f"""# {project} 当前状态

> 项目级快照，不是任务流水账。

- 初始化时间：{stamp}
- 技术栈：{stacks}
- 依赖清单：{manifests}
- 检测源码文件：{info["source_count"]}
- 检测测试候选：{info["test_count"]}
- 当前阶段：等待 Agent 完成真实代码阅读和首轮验证

## 已知限制

- 自动扫描不能替代源码理解。
- 真实测试与部署命令尚未验证。
""",
    )
    write(ROOT / "docs" / "ai" / "HANDOFF.md", handoff_text(project, info, stamp))

    readme = ROOT / "README.md"
    if readme.is_file() and readme.read_text(encoding="utf-8").startswith(
        "# 无痛跨设备跨 Agent 跨模型开发基项目"
    ):
        write(
            readme,
            f"""# {project}

{description}

## 开发与接续

本项目使用仓库内实时交接和自动检查点。开始任务前阅读 [AGENTS.md](AGENTS.md) 和 [实时交接](docs/ai/HANDOFF.md)。

```powershell
python scripts/verify.py
python scripts/handoff.py checkpoint --message "handoff: 简要说明" --push
```

架构、功能定位、验证和项目状态位于 [docs/ai](docs/ai/)。
""",
        )

    marker.update(
        {
            "repository_role": "project",
            "bootstrap_state": "initialized",
            "project_name": project,
            "project_description": description,
            "initialized_at": stamp,
        }
    )
    MARKER.write_text(
        json.dumps(marker, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Initialized {project}")
    print(f"Stacks: {stacks}")
    print(f"Manifests: {manifests}")
    print(f"Source files detected: {info['source_count']}")
    print(f"Test candidates detected: {info['test_count']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
