# === Stage 12: Поиск дубликатов ===
# Project: HikeBook
from typing import Iterable, List, Tuple


def normalize(text: str) -> str:
    return " ".join(text.lower().split())


def _fuzzy_match(values: List[str], target: str, tolerance: int = 1) -> bool:
    if not target:
        return False
    target = normalize(target)
    for value in values:
        value = normalize(value)
        if not value:
            continue
        if value == target:
            return True
        if abs(len(value) - len(target)) > tolerance:
            continue
        if value[: len(target)] == target or value[len(target):] == target:
            return True
        distance = sum(1 for a, b in zip(value, target) if a != b) + abs(len(value) - len(target))
        if distance <= max(1, tolerance):
            return True
    return False


def find_duplicate_hikes(hikes: Iterable[dict]) -> List[dict]:
    duplicates: List[dict] = []
    seen: List[dict] = []
    for hike in hikes:
        name = normalize(hike.get("name", ""))
        region = normalize(hike.get("region", ""))
        distance = normalize(hike.get("distance", ""))
        difficulty = normalize(hike.get("difficulty", ""))
        signature = (name, region, distance, difficulty)
        is_duplicate = any(
            _fuzzy_match(seen_names, name)
            and _fuzzy_match(seen_regions, region)
            and _fuzzy_match(seen_distances, distance)
            and _fuzzy_match(seen_difficulties, difficulty)
            for seen_names, seen_regions, seen_distances, seen_difficulties in seen
        )
        if is_duplicate:
            duplicates.append(hike)
        else:
            seen.append(signature)
    return duplicates


def group_duplicate_hikes(hikes: Iterable[dict]) -> List[List[dict]]:
    groups: List[List[dict]] = []
    seen: List[dict] = []
    for hike in hikes:
        name = normalize(hike.get("name", ""))
        region = normalize(hike.get("region", ""))
        distance = normalize(hike.get("distance", ""))
        difficulty = normalize(hike.get("difficulty", ""))
        signature = (name, region, distance, difficulty)
        matches = False
        for group, group_signature in zip(groups, seen):
            if (
                _fuzzy_match(group_signature[0], name)
                and _fuzzy_match(group_signature[1], region)
                and _fuzzy_match(group_signature[2], distance)
                and _fuzzy_match(group_signature[3], difficulty)
            ):
                group.append(hike)
                matches = True
                break
        if not matches:
            groups.append([hike])
            seen.append(signature)
    return [group for group in groups if len(group) > 1]
