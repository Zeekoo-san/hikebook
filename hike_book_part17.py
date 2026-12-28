# === Stage 17: Просмотр истории ===
# Project: HikeBook
"""HikeBook — Stage 17: compact trip history view.

A self-contained module that renders a single trip record in a compact
one-line format suitable for logs and shell output.
"""

from datetime import date


COMPACT_WIDTH = 78


def _pad(text: str, width: int) -> str:
    """Left-align text and pad with spaces up to the given width."""
    return text.ljust(width)[:width]


def _truncate(text: str, width: int) -> str:
    """Truncate text to fit within the given width."""
    if len(text) <= width:
        return text
    if width <= 1:
        return text[:width]
    return text[: width - 1] + "…"


def format_compact(trip: dict) -> str:
    """Render a trip record as a single compact line.

    The trip dictionary must contain the keys: id, name, region,
    distance_km, difficulty, and start_date.
    """
    parts = [
        _pad(f"[#{trip.get('id')}] {trip.get('name', '')}", 40),
        _truncate(f"{trip.get('region', '')}", 18),
        _truncate(f"{trip.get('distance_km')} km", 12),
        _truncate(trip.get('difficulty', ''), 14),
        _truncate(str(trip.get('start_date', '')), 12),
    ]
    return " | ".join(parts)


def format_history(lines: list[str]) -> str:
    """Join several compact lines into a single history block."""
    return "\n".join(lines)


def show_trip(trip: dict) -> None:
    """Print a single trip record in compact form."""
    print(format_compact(trip))


if __name__ == "__main__":
    demo = {
        "id": 42,
        "name": "Alpine Ridge Traverse",
        "region": "Caucasus",
        "distance_km": 24.5,
        "difficulty": "Hard",
        "start_date": date(2024, 6, 15),
    }
    print(show_trip(demo))
