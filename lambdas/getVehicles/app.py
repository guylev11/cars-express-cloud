from __future__ import annotations

from typing import Any, Dict

from lambdas.shared.business import filter_vehicles
from lambdas.shared.http import get_query_params, response
from lambdas.shared.repository import get_repository


def handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """Lambda handler for GET /vehicles.

    Optional query filters:
    - manufacturer
    - category
    - branch
    - maxPrice
    """
    try:
        repo = get_repository()
        filters = get_query_params(event)
        vehicles = filter_vehicles(repo.list_vehicles(), filters)
        return response(200, vehicles)
    except Exception as exc:  # Keep safe error response for demo stability.
        print(f"getVehicles failed: {exc}")
        return response(500, {"error": "Failed to load vehicles"})
