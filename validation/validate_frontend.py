from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "frontend/index.html",
    "frontend/dashboard.html",
    "frontend/styles.css",
    "frontend/app.js",
    "frontend/dashboard.js",
    "frontend/config.js",
    "frontend/demo-data/vehicles.json",
]
REQUIRED_TEXT = {
    "frontend/index.html": ["CarsExpress Cloud", "rentalForm", "vehiclesGrid"],
    "frontend/dashboard.html": ["dashboardCards"],
    "frontend/app.js": ["CARS_EXPRESS_API_BASE_URL", "/vehicles", "/rentals"],
    "frontend/dashboard.js": ["CARS_EXPRESS_API_BASE_URL", "/dashboard"],
}


def main() -> int:
    errors: list[str] = []
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"Missing frontend file: {rel}")

    for rel, terms in REQUIRED_TEXT.items():
        text = (ROOT / rel).read_text(encoding="utf-8") if (ROOT / rel).exists() else ""
        for term in terms:
            if term not in text:
                errors.append(f"Missing term {term!r} in {rel}")

    try:
        vehicles = json.loads((ROOT / "frontend/demo-data/vehicles.json").read_text(encoding="utf-8"))
        if len(vehicles) < 5:
            errors.append("Expected at least 5 frontend demo vehicles")
    except Exception as exc:
        errors.append(f"Frontend demo JSON invalid: {exc}")

    for js_file in ("frontend/app.js", "frontend/dashboard.js"):
        node_check = subprocess.run(["node", "--check", js_file], cwd=ROOT, capture_output=True, text=True)
        print(node_check.stdout)
        print(node_check.stderr)
        if node_check.returncode != 0:
            errors.append(f"{js_file} failed node syntax check")

    if errors:
        print("FRONTEND VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("FRONTEND VALIDATION PASSED")
    print("Static frontend is ready for local demo and later S3 hosting.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
