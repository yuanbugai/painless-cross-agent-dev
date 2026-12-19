#!/usr/bin/env python3
"""Optional continuous-deployment entrypoint.

Set the repository variable DEPLOY_COMMAND, or replace this script with the
project's real deployment procedure once the target environment is known.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    command = os.environ.get("DEPLOY_COMMAND", "").strip()
    if not command:
        print("DEPLOY_COMMAND is not configured; deployment skipped.")
        return 0
    print(f"+ {command}", flush=True)
    result = subprocess.run(command, cwd=ROOT, shell=True)
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
