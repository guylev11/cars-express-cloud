from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "cars-express-lambdas.zip"
INCLUDE_EXTENSIONS = {".py"}


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted((ROOT / "lambdas").rglob("*")):
            if path.is_file() and path.suffix in INCLUDE_EXTENSIONS:
                zf.write(path, path.relative_to(ROOT))
    print(f"Created {OUT}")
    print("Upload this zip to all Lambda functions. Handlers:")
    print("- lambdas.getVehicles.app.handler")
    print("- lambdas.createRental.app.handler")
    print("- lambdas.getDashboardStats.app.handler")
    print("- lambdas.sendConfirmation.app.handler  [SES – optional standalone]")


if __name__ == "__main__":
    main()
