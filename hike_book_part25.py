# === Stage 25: Что требует внимания ===
# Project: HikeBook
from datetime import date


def _parse_date(value):
    if value is None:
        return None
    if isinstance(value, date):
        return value
    text = str(value).strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y", "%d %b %Y"):
        try:
            return date.fromisoformat(text[:10])
        except ValueError:
            try:
                return date.fromformat(text, fmt)
            except (ValueError, TypeError):
                continue
    return None


def is_overdue(hike):
    return _parse_date(hike.get("completed_at")) < _parse_date(hike.get("planned_at"))


def is_stuck(hike):
    return (
        _parse_date(hike.get("started_at")) is not None
        and _parse_date(hike.get("ended_at")) is None
        and (date.today() - _parse_date(hike.get("started_at"))).days > 30
    )


def completeness(hike):
    score = 0
    total = 0
    for field in ("planned_at", "completed_at", "started_at", "ended_at"):
        total += 1
        if _parse_date(hike.get(field)) is not None:
            score += 1
    return (score, total)


def needs_attention(hikes):
    result = {"overdue": [], "stuck": [], "incomplete": []}
    for hike in hikes:
        if is_overdue(hike):
            result["overdue"].append(hike)
        if is_stuck(hike):
            result["stuck"].append(hike)
        score, total = completeness(hike)
        if total and score / total < 0.5:
            result["incomplete"].append(hike)
    return result


def summarize_attention(hikes):
    report = needs_attention(hikes)
    lines = [
        "Attention summary",
        "==================",
        f"Overdue hikes: {len(report['overdue'])}",
        f"Stuck hikes: {len(report['stuck'])}",
        f"Incomplete hikes: {len(report['incomplete'])}",
    ]
    for hike in report["overdue"]:
        lines.append(f"  - {hike.get('title')} (planned {hike.get('planned_at')})")
    for hike in report["stuck"]:
        lines.append(f"  - {hike.get('title')} (started {hike.get('started_at')})")
    for hike in report["incomplete"]:
        lines.append(f"  - {hike.get('title')} (filled {completeness(hike)[0]}/{completeness(hike)[1]})")
    return "\n".join(lines)
