# === Stage 23: Сравнение периодов ===
# Project: HikeBook
from __future__ import annotations


def _to_number(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _to_int(value) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


class PeriodComparison:
    def __init__(self, first, second):
        self.first = first
        self.second = second

    @property
    def distance_delta(self) -> float:
        return _to_number(self.second.get("distance")) - _to_number(
            self.first.get("distance")
        )

    @property
    def stop_delta(self) -> int:
        return _to_int(self.second.get("stops")) - _to_int(self.first.get("stops"))

    @property
    def region_delta(self) -> str:
        first_region = str(self.first.get("region", "")).strip()
        second_region = str(self.second.get("region", "")).strip()
        if not first_region:
            return "new"
        if not second_region:
            return "removed"
        return "same" if first_region == second_region else "changed"

    def summary(self) -> dict:
        return {
            "distance_delta": round(self.distance_delta, 2),
            "stop_delta": self.stop_delta,
            "region_delta": self.region_delta,
        }


def compare_periods(first, second) -> dict:
    return PeriodComparison(first, second).summary()


if __name__ == "__main__":
    earlier = {
        "name": "River Trail",
        "region": "Carpathians",
        "distance": 12.5,
        "stops": 3,
    }
    later = {
        "name": "Summit Loop",
        "region": "Alps",
        "distance": 18.0,
        "stops": 5,
    }
    print(compare_periods(earlier, later))
