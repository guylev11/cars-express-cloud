from __future__ import annotations

from datetime import date
from typing import Dict, Iterable, List

REQUIRED_RENTAL_FIELDS = ["vehicleId", "customerName", "customerEmail", "startDate", "endDate"]


def parse_iso_date(value: str, field_name: str) -> date:
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string in YYYY-MM-DD format")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{field_name} must be a valid date in YYYY-MM-DD format") from exc


def validate_required_fields(payload: Dict[str, object], required_fields: Iterable[str] = REQUIRED_RENTAL_FIELDS) -> List[str]:
    missing = []
    for field in required_fields:
        value = payload.get(field)
        if value is None or (isinstance(value, str) and value.strip() == ""):
            missing.append(field)
    return missing


def validate_rental_dates(start_date: str, end_date: str) -> tuple[date, date]:
    start = parse_iso_date(start_date, "startDate")
    end = parse_iso_date(end_date, "endDate")
    if end <= start:
        raise ValueError("endDate must be later than startDate")
    return start, end


def ranges_overlap(start_a: date, end_a: date, start_b: date, end_b: date) -> bool:
    """Half-open date ranges overlap if a starts before b ends and b starts before a ends."""
    return start_a < end_b and start_b < end_a
