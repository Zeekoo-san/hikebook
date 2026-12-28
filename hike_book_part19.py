# === Stage 19: Недельный отчёт ===
# Project: HikeBook
from datetime import timedelta


def build_weekly_report(hike, stops):
    """Return a textual weekly report for a hike and its stops."""
    lines = []
    lines.append("Weekly Report: " + hike["name"])
    lines.append("Region: " + str(hike["region"]))
    lines.append("Distance: " + str(hike["distance"]))
    lines.append("Difficulty: " + str(hike["difficulty"]))
    lines.append("")

    header = "Day".ljust(10) + "Stop".ljust(20) + "Weather"
    lines.append(header)
    lines.append("-" * len(header))

    for stop in stops:
        day = stop["day"]
        stop_name = stop["name"]
        weather = stop["weather"]
        lines.append(day.ljust(10) + stop_name.ljust(20) + weather)

    return "\n".join(lines)


def parse_week_dates(start_date):
    """Return a list of seven date strings starting from start_date."""
    dates = []
    current = start_date
    for _ in range(7):
        dates.append(current.strftime("%Y-%m-%d"))
        current = current + timedelta(days=1)
    return dates


def summarize_stops(stops):
    """Return a summary of stop information."""
    total = len(stops)
    return "Total stops: " + str(total)


def generate_report(hike, stops):
    """Generate the full weekly report including summaries."""
    report = build_weekly_report(hike, stops)
    summary = summarize_stops(stops)
    return report + "\n" + summary
