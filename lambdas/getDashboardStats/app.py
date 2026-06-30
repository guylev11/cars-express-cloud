from __future__ import annotations

from typing import Any, Dict

from lambdas.shared.business import build_dashboard_stats
from lambdas.shared.http import response
from lambdas.shared.repository import get_repository


def handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """Lambda handler for GET /dashboard."""
    try:
        repo = get_repository()
        stats = build_dashboard_stats(repo.list_vehicles(), repo.list_rentals())
        return response(200, stats)
    except Exception as exc:
        print(f"getDashboardStats failed: {exc}")
        return response(500, {"error": "Failed to load dashboard stats"})
