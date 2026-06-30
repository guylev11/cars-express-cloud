from __future__ import annotations

from collections import Counter
from typing import Any, Dict, Iterable, List

from .validation import parse_iso_date, ranges_overlap


def filter_vehicles(vehicles: Iterable[Dict[str, Any]], filters: Dict[str, str]) -> List[Dict[str, Any]]:
    manufacturer = (filters.get("manufacturer") or "").strip().lower()
    category = (filters.get("category") or "").strip().lower()
    branch = (filters.get("branch") or "").strip().lower()
    max_price = filters.get("maxPrice")

    result = []
    for vehicle in vehicles:
        if manufacturer and manufacturer not in str(vehicle.get("manufacturer", "")).lower():
            continue
        if category and category != str(vehicle.get("category", "")).lower():
            continue
        if branch and branch != str(vehicle.get("branch", "")).lower():
            continue
        if max_price:
            try:
                if float(vehicle.get("pricePerDay", 0)) > float(max_price):
                    continue
            except (TypeError, ValueError):
                continue
        if vehicle.get("status", "active") != "active":
            continue
        result.append(vehicle)
    return sorted(result, key=lambda v: (str(v.get("manufacturer", "")), str(v.get("model", ""))))


def find_overlapping_rental(rentals: Iterable[Dict[str, Any]], vehicle_id: str, start_date: str, end_date: str) -> Dict[str, Any] | None:
    requested_start = parse_iso_date(start_date, "startDate")
    requested_end = parse_iso_date(end_date, "endDate")
    for rental in rentals:
        if rental.get("vehicleId") != vehicle_id:
            continue
        if rental.get("status") not in {"confirmed", "active"}:
            continue
        rental_start = parse_iso_date(str(rental.get("startDate")), "rental.startDate")
        rental_end = parse_iso_date(str(rental.get("endDate")), "rental.endDate")
        if ranges_overlap(requested_start, requested_end, rental_start, rental_end):
            return rental
    return None


def build_dashboard_stats(vehicles: List[Dict[str, Any]], rentals: List[Dict[str, Any]]) -> Dict[str, Any]:
    active_rentals = [r for r in rentals if r.get("status") in {"confirmed", "active"}]
    vehicle_by_id = {v.get("vehicleId"): v for v in vehicles}
    category_counter: Counter[str] = Counter()
    branch_counter: Counter[str] = Counter()

    for rental in active_rentals:
        vehicle = vehicle_by_id.get(rental.get("vehicleId"))
        if not vehicle:
            continue
        category_counter[str(vehicle.get("category", "Unknown"))] += 1
        branch_counter[str(vehicle.get("branch", "Unknown"))] += 1

    return {
        "totalVehicles": len(vehicles),
        "activeRentals": len(active_rentals),
        "availableVehiclesDemo": max(len(vehicles) - len({r.get("vehicleId") for r in active_rentals}), 0),
        "rentalsByCategory": dict(category_counter),
        "rentalsByBranch": dict(branch_counter),
    }
