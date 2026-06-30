from __future__ import annotations

import importlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "lambdas/shared/http.py",
    "lambdas/shared/repository.py",
    "lambdas/shared/validation.py",
    "lambdas/shared/business.py",
    "lambdas/getVehicles/app.py",
    "lambdas/createRental/app.py",
    "lambdas/getDashboardStats/app.py",
    "tests/test_backend_local.py",
    "docs/09-local-backend-guide.md",
    "docs/10-aws-lambda-prep.md",
]

REQUIRED_HANDLERS = [
    "lambdas.getVehicles.app",
    "lambdas.createRental.app",
    "lambdas.getDashboardStats.app",
]


def main() -> int:
    errors: list[str] = []

    for rel_path in REQUIRED_FILES:
        if not (ROOT / rel_path).exists():
            errors.append(f"Missing file: {rel_path}")

    sys.path.insert(0, str(ROOT))
    for module_name in REQUIRED_HANDLERS:
        try:
            module = importlib.import_module(module_name)
            if not callable(getattr(module, "handler", None)):
                errors.append(f"Missing handler function in {module_name}")
        except Exception as exc:
            errors.append(f"Failed importing {module_name}: {exc}")

    test_result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v"],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    print(test_result.stdout)
    print(test_result.stderr)
    if test_result.returncode != 0:
        errors.append("Local backend tests failed")

    if errors:
        print("STAGE 2 VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("STAGE 2 VALIDATION PASSED")
    print("Local Lambda-compatible backend is working and ready for AWS setup.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
