# === Stage 14: Массовое обновление ===
# Project: HikeBook
from typing import Callable


def preview_batch_update(
    hikes: list[dict],
    predicate: Callable[[dict], bool],
    changes: dict[str, Callable[[dict], object]],
) -> tuple[list[dict], list[dict], list[str]]:
    """Return (matched, proposed, messages) for a batch update.

    ``matched``    – hikes satisfying ``predicate``
    ``proposed``   – copies with the changes applied
    ``messages``   – one-line descriptions of each change
    """
    matched: list[dict] = []
    proposed: list[dict] = []
    messages: list[str] = []

    for hike in hikes:
        if not predicate(hike):
            continue
        matched.append(hike)
        modified = dict(hike)
        for field, apply_change in changes.items():
            modified[field] = apply_change(modified)
            messages.append(
                f"{hike.get('name', 'hike')}: {field} -> {modified[field]}"
            )
        proposed.append(modified)

    return matched, proposed, messages


def build_condition_by_region(
    regions: list[str],
) -> Callable[[dict], bool]:
    """Build a predicate that matches hikes in any of the given regions."""
    target = set(regions)

    def matches(hike: dict) -> bool:
        return hike.get("region") in target

    return matches


def build_condition_by_min_distance(
    minimum: float,
) -> Callable[[dict], bool]:
    """Build a predicate that matches hikes at least ``minimum`` km long."""

    def matches(hike: dict) -> bool:
        return float(hike.get("distance", 0) or 0) >= minimum

    return matches


def build_condition_by_difficulty(
    difficulty: object,
) -> Callable[[dict], bool]:
    """Build a predicate that matches hikes with the given difficulty."""

    def matches(hike: dict) -> bool:
        return hike.get("difficulty") == difficulty

    return matches


def apply_proposed_batch(
    hikes: list[dict],
    proposed: list[dict],
) -> None:
    """Replace hikes in place with the proposed updated versions."""
    for index, hike in enumerate(hikes):
        hikes[index] = proposed[index]
