# === Stage 24: Активность по дням недели ===
# Project: HikeBook
from collections import Counter


def activity_map(hikes):
    """Return a text activity map showing hike counts per weekday.

    Args:
        hikes: iterable of hike dicts. Each hike must contain at least
            the keys "name", "region", "distance" and "difficulty",
            plus an optional "start_weekday" key (0-6, Monday-Sunday).
            When "start_weekday" is missing the hike is skipped.

    Returns:
        A single string with a header, a per-day bar chart and a legend.
    """
    counts = Counter()
    skipped = 0
    for hike in hikes:
        start = hike.get("start_weekday")
        if start is None:
            skipped += 1
            continue
        if not isinstance(start, int):
            skipped += 1
            continue
        counts[start] += 1

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    lines = []
    lines.append("Activity by weekday:")
    lines.append("Hikes analyzed: {}".format(sum(counts.values())))
    lines.append("Hikes skipped (no weekday): {}".format(skipped))
    lines.append("")
    max_count = max(counts.values()) if counts else 1
    bar_len = 20
    for index, name in enumerate(days):
        value = counts.get(index, 0)
        filled = int(round((value / max_count) * bar_len)) if value else 0
        bar = "#" * filled
        lines.append("{:<6}: {} {}".format(name, bar, value))
    lines.append("")
    lines.append("Legend: each '#' represents {} hikes.".format(bar_len // max(max_count, 1)))
    return "\n".join(lines)
