from __future__ import annotations

import json
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List


DEFAULT_DATA_DIR = Path(__file__).resolve().parents[2] / "database"


class LocalJsonRepository:
    """Simple local repository used for development and validation before AWS deployment."""

    def __init__(self, data_dir: str | Path | None = None) -> None:
        self.data_dir = Path(data_dir or os.environ.get("LOCAL_DATA_DIR") or DEFAULT_DATA_DIR)
        self.vehicles_path = self.data_dir / "vehicles.seed.json"
        self.rentals_path = self.data_dir / "rentals.seed.json"

    def _read_json(self, path: Path) -> List[Dict[str, Any]]:
        if not path.exists():
            return []
        return json.loads(path.read_text(encoding="utf-8"))

    def _write_json(self, path: Path, data: List[Dict[str, Any]]) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def list_vehicles(self) -> List[Dict[str, Any]]:
        return self._read_json(self.vehicles_path)

    def list_rentals(self) -> List[Dict[str, Any]]:
        return self._read_json(self.rentals_path)

    def get_vehicle(self, vehicle_id: str) -> Dict[str, Any] | None:
        return next((vehicle for vehicle in self.list_vehicles() if vehicle.get("vehicleId") == vehicle_id), None)

    def create_rental(self, rental: Dict[str, Any]) -> Dict[str, Any]:
        rentals = self.list_rentals()
        rental = dict(rental)
        rental.setdefault("rentalId", f"rent-{uuid.uuid4().hex[:8]}")
        rental.setdefault("status", "confirmed")
        rental.setdefault("createdAt", datetime.now(timezone.utc).isoformat())
        rentals.append(rental)
        self._write_json(self.rentals_path, rentals)
        return rental


class DynamoDbRepository:
    """AWS repository used by Lambda when RUN_MODE=aws.

    Required environment variables:
    - VEHICLES_TABLE
    - RENTALS_TABLE
    """

    def __init__(self) -> None:
        import boto3  # Imported lazily so local tests do not require boto3.

        self.dynamodb = boto3.resource("dynamodb")
        self.vehicles_table = self.dynamodb.Table(os.environ["VEHICLES_TABLE"])
        self.rentals_table = self.dynamodb.Table(os.environ["RENTALS_TABLE"])

    @staticmethod
    def _scan_all(table: Any) -> List[Dict[str, Any]]:
        items: List[Dict[str, Any]] = []
        response = table.scan()
        items.extend(response.get("Items", []))
        while "LastEvaluatedKey" in response:
            response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"])
            items.extend(response.get("Items", []))
        return items

    def list_vehicles(self) -> List[Dict[str, Any]]:
        return self._scan_all(self.vehicles_table)

    def list_rentals(self) -> List[Dict[str, Any]]:
        return self._scan_all(self.rentals_table)

    def get_vehicle(self, vehicle_id: str) -> Dict[str, Any] | None:
        response = self.vehicles_table.get_item(Key={"vehicleId": vehicle_id})
        return response.get("Item")

    def create_rental(self, rental: Dict[str, Any]) -> Dict[str, Any]:
        rental = dict(rental)
        rental.setdefault("rentalId", f"rent-{uuid.uuid4().hex[:8]}")
        rental.setdefault("status", "confirmed")
        rental.setdefault("createdAt", datetime.now(timezone.utc).isoformat())
        self.rentals_table.put_item(Item=rental)
        return rental


def get_repository() -> LocalJsonRepository | DynamoDbRepository:
    if os.environ.get("RUN_MODE", "local").lower() == "aws":
        return DynamoDbRepository()
    return LocalJsonRepository()
