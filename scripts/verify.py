#!/usr/bin/env python3
"""Single local and CI verification entrypoint for this project."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Agents add project-specific test, lint, type-check, syntax, and build commands.
COMMANDS = [
    [sys.executable, "scripts/audit_context.py", "--strict"],
    [sys.executable, "scripts/handoff.py", "check"],
]


def main() -> int:
    for command in COMMANDS:
        print("+", " ".join(command), flush=True)
        result = subprocess.run(command, cwd=ROOT)
        if result.returncode != 0:
            return result.returncode
    print("Verification: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
