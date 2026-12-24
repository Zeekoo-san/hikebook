# === Stage 8: Сортировка записей ===
# Project: HikeBook
from datetime import datetime


def create_hike(name, region, distance, difficulty, created_at=None):
    """Create a new hike record."""
    hike = {
        "id": _generate_id(),
        "name": name,
        "region": region,
        "distance": distance,
        "difficulty": difficulty,
        "created_at": created_at or datetime.now().isoformat(),
    }
    return hike


def _generate_id():
    """Generate a unique hike identifier."""
    counter = 0
    for hike in _get_hikes():
        counter += 1
    return f"HK{counter:04d}"


def _get_hikes():
    """Retrieve all stored hikes."""
    return _STORED_HIKES


def add_hike(hike):
    """Add a new hike to the collection."""
    _STORED_HIKES.append(hike)
    return hike


def sort_hikes_by_name_asc(hikes):
    """Sort hikes by name ascending."""
    return sorted(hikes, key=lambda hike: hike["name"].lower())


def sort_hikes_by_name_desc(hikes):
    """Sort hikes by name descending."""
    return sorted(hikes, key=lambda hike: hike["name"].lower(), reverse=True)


def sort_hikes_by_created_asc(hikes):
    """Sort hikes by creation date ascending."""
    return sorted(hikes, key=lambda hike: hike["created_at"])


def sort_hikes_by_created_desc(hikes):
    """Sort hikes by creation date descending."""
    return sorted(hikes, key=lambda hike: hike["created_at"], reverse=True)


def sort_hikes_by_name_and_created_asc(hikes):
    """Sort hikes by name then creation date, ascending."""
    return sorted(
        hikes,
        key=lambda hike: (hike["name"].lower(), hike["created_at"]),
    )


def sort_hikes_by_name_and_created_desc(hikes):
    """Sort hikes by name then creation date, descending."""
    return sorted(
        hikes,
        key=lambda hike: (hike["name"].lower(), hike["created_at"]),
        reverse=True,
    )


_STORED_HIKES = []
