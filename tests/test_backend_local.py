import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path

from lambdas.createRental.app import handler as create_rental
from lambdas.getDashboardStats.app import handler as get_dashboard
from lambdas.getVehicles.app import handler as get_vehicles

ROOT = Path(__file__).resolve().parents[1]
DB_DIR = ROOT / "database"


def event(body=None, query=None):
    return {
        "body": json.dumps(body) if body is not None else None,
        "queryStringParameters": query or None,
    }


def body(response):
    return json.loads(response["body"])


class BackendLocalTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.tmp.name)
        shutil.copy(DB_DIR / "vehicles.seed.json", self.data_dir / "vehicles.seed.json")
        shutil.copy(DB_DIR / "rentals.seed.json", self.data_dir / "rentals.seed.json")
        os.environ["LOCAL_DATA_DIR"] = str(self.data_dir)
        os.environ["RUN_MODE"] = "local"

    def tearDown(self):
        self.tmp.cleanup()
        os.environ.pop("LOCAL_DATA_DIR", None)

    def test_get_vehicles_returns_seed_data(self):
        res = get_vehicles(event(), None)
        self.assertEqual(res["statusCode"], 200)
        vehicles = body(res)
        self.assertGreaterEqual(len(vehicles), 5)
        self.assertTrue(any(v["vehicleId"] == "car-001" for v in vehicles))

    def test_get_vehicles_supports_category_filter(self):
        res = get_vehicles(event(query={"category": "SUV"}), None)
        self.assertEqual(res["statusCode"], 200)
        vehicles = body(res)
        self.assertGreaterEqual(len(vehicles), 1)
        self.assertTrue(all(v["category"] == "SUV" for v in vehicles))

    def test_create_rental_rejects_missing_fields(self):
        res = create_rental(event({"vehicleId": "car-001"}), None)
        self.assertEqual(res["statusCode"], 400)
        self.assertIn("fields", body(res))

    def test_create_rental_rejects_invalid_dates(self):
        res = create_rental(event({
            "vehicleId": "car-001",
            "customerName": "Demo",
            "customerEmail": "demo@example.com",
            "startDate": "2026-07-05",
            "endDate": "2026-07-04",
        }), None)
        self.assertEqual(res["statusCode"], 400)

    def test_create_rental_rejects_overlapping_booking(self):
        res = create_rental(event({
            "vehicleId": "car-001",
            "customerName": "Overlap Demo",
            "customerEmail": "overlap@example.com",
            "startDate": "2026-07-02",
            "endDate": "2026-07-04",
        }), None)
        self.assertEqual(res["statusCode"], 409)

    def test_create_rental_accepts_valid_booking(self):
        res = create_rental(event({
            "vehicleId": "car-002",
            "customerName": "Valid Demo",
            "customerEmail": "valid@example.com",
            "startDate": "2026-07-10",
            "endDate": "2026-07-12",
        }), None)
        self.assertEqual(res["statusCode"], 201)
        data = body(res)
        self.assertEqual(data["status"], "confirmed")
        self.assertTrue(data["rentalId"].startswith("rent-"))

        rentals = json.loads((self.data_dir / "rentals.seed.json").read_text(encoding="utf-8"))
        self.assertEqual(len(rentals), 2)

    def test_dashboard_stats(self):
        res = get_dashboard(event(), None)
        self.assertEqual(res["statusCode"], 200)
        data = body(res)
        self.assertEqual(data["totalVehicles"], 5)
        self.assertGreaterEqual(data["activeRentals"], 1)
        self.assertIn("rentalsByCategory", data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
