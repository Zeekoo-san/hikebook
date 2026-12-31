# === Stage 22: Текстовая гистограмма ===
# Project: HikeBook
from collections import Counter


def build_distance_histogram(dists):
    """Build a text histogram for distance values using block characters."""
    if not dists:
        return ""
    counts = Counter(dists)
    max_count = max(counts.values())
    blocks = "█"
    lines = []
    for value in sorted(counts):
        bar = blocks * int(round(counts[value] / max_count * 40))
        lines.append(f"{value:>6} km | {bar} ({counts[value]})")
    return "\n".join(lines)


def print_distance_histogram(dists):
    """Print the distance distribution histogram with a title."""
    print("Distance Distribution")
    print("=" * 40)
    print(build_distance_histogram(dists))
