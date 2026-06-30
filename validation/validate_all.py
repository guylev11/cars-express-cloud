from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMANDS = [
    [sys.executable, "validation/validate_stage1.py"],
    [sys.executable, "validation/validate_stage2.py"],
    [sys.executable, "validation/validate_frontend.py"],
]


def main() -> int:
    for command in COMMANDS:
        print(f"\n>>> Running: {' '.join(command)}")
        result = subprocess.run(command, cwd=ROOT, text=True)
        if result.returncode != 0:
            print("VALIDATION ALL FAILED")
            return result.returncode
    print("\nALL VALIDATIONS PASSED")
    print("Project baseline, local backend and static frontend are consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
