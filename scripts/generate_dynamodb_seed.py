from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path
from typing import Any, Dict

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "aws"


def to_ddb_attr(value: Any) -> Dict[str, str]:
    if isinstance(value, bool):
        return {"BOOL": value}
    if isinstance(value, int) or isinstance(value, float) or isinstance(value, Decimal):
        return {"N": str(value)}
    if value is None:
        return {"NULL": True}
    return {"S": str(value)}


def to_batch_items(items: list[dict[str, Any]]) -> list[dict[str, dict[str, dict[str, str]]]]:
    return [
        {"PutRequest": {"Item": {key: to_ddb_attr(value) for key, value in item.items()}}}
        for item in items
    ]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    vehicles = json.loads((ROOT / "database" / "vehicles.seed.json").read_text(encoding="utf-8"))
    rentals = json.loads((ROOT / "database" / "rentals.seed.json").read_text(encoding="utf-8"))

    files = {
        "seed-vehicles-dynamodb.json": {"Vehicles": to_batch_items(vehicles)},
        "seed-rentals-dynamodb.json": {"Rentals": to_batch_items(rentals)},
    }
    for filename, payload in files.items():
        path = OUT_DIR / filename
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Created {path}")


if __name__ == "__main__":
    main()
