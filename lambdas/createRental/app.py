from __future__ import annotations

from typing import Any, Dict

from lambdas.sendConfirmation.app import send_confirmation
from lambdas.shared.business import find_overlapping_rental
from lambdas.shared.http import parse_json_body, response
from lambdas.shared.repository import get_repository
from lambdas.shared.validation import validate_rental_dates, validate_required_fields


def handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """Lambda handler for POST /rentals."""
    try:
        payload = parse_json_body(event)
    except ValueError as exc:
        return response(400, {"error": str(exc)})

    missing_fields = validate_required_fields(payload)
    if missing_fields:
        return response(400, {"error": "Missing required fields", "fields": missing_fields})

    try:
        validate_rental_dates(str(payload["startDate"]), str(payload["endDate"]))
    except ValueError as exc:
        return response(400, {"error": "Invalid rental dates", "details": str(exc)})

    try:
        repo = get_repository()
        vehicle = repo.get_vehicle(str(payload["vehicleId"]))
        if vehicle is None or vehicle.get("status", "active") != "active":
            return response(404, {"error": "Vehicle not found or inactive"})

        overlapping = find_overlapping_rental(
            repo.list_rentals(),
            vehicle_id=str(payload["vehicleId"]),
            start_date=str(payload["startDate"]),
            end_date=str(payload["endDate"]),
        )
        if overlapping:
            return response(409, {"error": "Vehicle is not available for the selected dates"})

        rental = repo.create_rental({
            "vehicleId": str(payload["vehicleId"]),
            "customerName": str(payload["customerName"]),
            "customerEmail": str(payload["customerEmail"]),
            "startDate": str(payload["startDate"]),
            "endDate": str(payload["endDate"]),
            "status": "confirmed",
        })

        send_confirmation(rental, vehicle)

        return response(201, {
            "rentalId": rental["rentalId"],
            "status": rental["status"],
            "message": "Rental created successfully",
            "rental": rental,
        })
    except Exception as exc:
        print(f"createRental failed: {exc}")
        return response(500, {"error": "Failed to create rental"})
