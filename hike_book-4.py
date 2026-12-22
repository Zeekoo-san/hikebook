# === Stage 4: Редактирование записей ===
# Project: HikeBook
"""HikeBook stage 4: update hike entity by identifier with field validation."""

from typing import Any, Dict, List, Optional

ALLOWED_HIKE_FIELDS: Dict[str, type] = {
    "name": str,
    "region": str,
    "distance": float,
    "difficulty": str,
}

VALID_DIFFICULTIES: List[str] = ["easy", "moderate", "hard"]


def validate_hike_update_payload(payload: Dict[str, Any]) -> bool:
    """Return True if the given payload only contains updatable hike fields."""
    if not isinstance(payload, dict):
        return False

    for key in payload:
        if key not in ALLOWED_HIKE_FIELDS:
            return False

    return True


def validate_difficulty(value: Any) -> bool:
    """Return True if the value is a non-empty string from the valid set."""
    if not isinstance(value, str):
        return False
    return value in VALID_DIFFICULTIES


def update_hike_by_id(
    hikes: List[Dict[str, Any]],
    hike_id: Any,
    payload: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """Update the hike matching hike_id with only the allowed fields.

    Returns the updated hike dict, or None if no hike matches the id.
    """
    if hike_id is None or not validate_hike_update_payload(payload):
        return None

    for hike in hikes:
        if hike.get("id") == hike_id:
            for key, value in payload.items():
                if key == "difficulty":
                    if not validate_difficulty(value):
                        return None
                else:
                    hike[key] = value
            return hike

    return None
