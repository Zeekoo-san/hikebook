# === Stage 26: Экспорт в JSON ===
# Project: HikeBook
import json


def to_json(data, indent=2, sort_keys=True):
    """Serialize data into a JSON string with indentation and sorted keys."""
    return json.dumps(data, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


def build_hike_record(hike, stops):
    """Assemble a hike dictionary enriched with its list of stops."""
    return {
        "name": hike["name"],
        "region": hike["region"],
        "distance_km": hike["distance"],
        "difficulty": hike["difficulty"],
        "stops": stops,
    }


def build_stop_record(stop):
    """Assemble a stop dictionary with weather and gear fields."""
    return {
        "name": stop["name"],
        "distance_km": stop["distance"],
        "duration_min": stop["duration"],
        "weather": {
            "temperature_c": stop["weather"]["temperature"],
            "condition": stop["weather"]["condition"],
            "wind_kph": stop["weather"]["wind"],
        },
        "gear": stop["gear"],
    }


def export_hikes(hikes, stops_by_hike):
    """Export a collection of hikes with their stops as a JSON string."""
    result = []
    for hike in hikes:
        stops = [build_stop_record(stop) for stop in stops_by_hike.get(hike["name"], [])]
        result.append(build_hike_record(hike, stops))
    return to_json(result)


if __name__ == "__main__":
    hikes = [
        {"name": "Alps Trail", "region": "Europe", "distance": 22.5, "difficulty": "hard"},
        {"name": "Meadow Loop", "region": "Europe", "distance": 8.0, "difficulty": "easy"},
    ]
    stops_by_hike = {
        "Alps Trail": [
            {"name": "Base Camp", "distance": 0.0, "duration": 30,
             "weather": {"temperature": 5, "condition": "cloudy", "wind": 12},
             "gear": ["jacket", "boots"]},
            {"name": "Summit", "distance": 22.5, "duration": 180,
             "weather": {"temperature": -2, "condition": "snow", "wind": 30},
             "gear": ["tent", "stove"]},
        ],
        "Meadow Loop": [
            {"name": "Start", "distance": 0.0, "duration": 10,
             "weather": {"temperature": 15, "condition": "sunny", "wind": 5},
             "gear": ["water", "snack"]},
        ],
    }
    print(export_hikes(hikes, stops_by_hike))
