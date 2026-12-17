# === Stage 1: Каркас модуля ===
# Project: HikeBook
from dataclasses import dataclass, field
from typing import List


@dataclass
class Hike:
    """A hiking trip with basic metadata."""

    title: str
    region: str
    distance_km: float
    difficulty: str


def demo_hikes() -> List[Hike]:
    """Return a couple of example hikes for quick testing."""

    return [
        Hike(title="River Valley Loop", region="Far North", distance_km=12.5, difficulty="Easy"),
        Hike(title="Alpine Ridge Traverse", region="Southern Mountains", distance_km=24.0, difficulty="Hard"),
    ]


def main() -> None:
    """Print a short introduction to the HikeBook project."""

    hikes = demo_hikes()
    print("HikeBook — a hiking diary project.")
    print(f"Demo entries: {len(hikes)}")
    for hike in hikes:
        print(f"- {hike.title} | {hike.region} | {hike.distance_km} km | {hike.difficulty}")


if __name__ == "__main__":
    main()
