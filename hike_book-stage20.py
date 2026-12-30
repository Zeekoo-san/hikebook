# === Stage 20: Месячный отчёт ===
# Project: HikeBook
from collections import Counter
from datetime import date


def build_month_report(trips, reference_date=None):
    if reference_date is None:
        reference_date = date.today()
    current_month = reference_date
    previous_month = reference_date.replace(day=1, month=reference_date.month - 1)
    if previous_month.month == 12:
        previous_month = previous_month.replace(year=reference_date.year - 1)

    current_trips = [t for t in trips if t["date"].year == current_month.year and t["date"].month == current_month.month]
    previous_trips = [t for t in trips if t["date"].year == previous_month.year and t["date"].month == previous_month.month]

    current_total_distance = sum(t["distance"] for t in current_trips)
    previous_total_distance = sum(t["distance"] for t in previous_trips)

    current_trips_count = len(current_trips)
    previous_trips_count = len(previous_trips)

    current_total_days = sum(t["days"] for t in current_trips)
    previous_total_days = sum(t["days"] for t in previous_trips)

    current_regions = Counter(t["region"] for t in current_trips)
    previous_regions = Counter(t["region"] for t in previous_trips)

    def change(old_value, new_value):
        if old_value == 0:
            return 0.0 if new_value == 0 else 100.0
        return round(((new_value - old_value) / old_value) * 100, 1)

    report = {
        "month": current_month.isoformat(),
        "trips_count": current_trips_count,
        "total_distance_km": current_total_distance,
        "total_days": current_total_days,
        "previous_trips_count": previous_trips_count,
        "previous_total_distance_km": previous_total_distance,
        "previous_total_days": previous_total_days,
        "distance_change_pct": change(previous_total_distance, current_total_distance),
        "trips_change_pct": change(previous_trips_count, current_trips_count),
        "days_change_pct": change(previous_total_days, current_total_days),
        "top_regions_current": current_regions.most_common(3),
        "top_regions_previous": previous_regions.most_common(3),
    }
    return report
