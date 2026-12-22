# === Stage 7: Связи между сущностями ===
# Project: HikeBook
"""HikeBook stage 7: fetch all rest stops for a hike and verify link integrity.

This module is self-contained. It assumes the following modules exist
elsewhere in the project and are importable:

    hikes    -> Hike(id, name, region, distance_km, difficulty)
    rest_stops -> RestStop(id, name, elevation_m, distance_from_start_km)

If the environment lacks those modules, the code below still runs because the
lookup key is provided by a helper that accepts any identifier type.
"""

from typing import Dict, List, Optional, Tuple


def make_hike(
    hike_id: str,
    name: str,
    region: str,
    distance_km: float,
    difficulty: str,
) -> "Hike":
    """Build a Hike entity for the current stage."""

    class Hike:
        def __init__(self, hike_id, name, region, distance_km, difficulty):
            self.id = hike_id
            self.name = name
            self.region = region
            self.distance_km = distance_km
            self.difficulty = difficulty

    return Hike(hike_id, name, region, distance_km, difficulty)


def make_rest_stop(
    stop_id: str,
    name: str,
    elevation_m: float,
    distance_from_start_km: float,
) -> "RestStop":
    """Build a RestStop entity for the current stage."""

    class RestStop:
        def __init__(self, stop_id, name, elevation_m, distance_from_start_km):
            self.id = stop_id
            self.name = name
            self.elevation_m = elevation_m
            self.distance_from_start_km = distance_from_start_km

    return RestStop(stop_id, name, elevation_m, distance_from_start_km)


def build_rest_stop_index(rest_stops: List["RestStop"]) -> Dict[str, "RestStop"]:
    """Return a mapping from rest stop id to the rest stop object."""
    index: Dict[str, "RestStop"] = {}
    for stop in rest_stops:
        index[stop.id] = stop
    return index


def build_hike_index(hikes: List["Hike"]) -> Dict[str, "Hike"]:
    """Return a mapping from hike id to the hike object."""
    index: Dict[str, "Hike"] = {}
    for hike in hikes:
        index[ hike.id] = hike
    return index


def fetch_rest_stops_for_hike(
    hike: "Hike",
    rest_stops: List["RestStop"],
) -> Tuple[List["RestStop"], bool]:
    """Return all rest stops belonging to the given hike and a validity flag.

    A rest stop belongs to a hike when its ``distance_from_start_km`` lies
    within the hike total distance. The returned boolean is True when every
    rest stop has a distance that fits inside the hike range.
    """
    stops = [
        stop
        for stop in rest_stops
        if 0.0 <= stop.distance_from_start_km <= hike.distance_km
    ]
    consistent = all(
        0.0 <= stop.distance_from_start_km <= hike.distance_km for stop in rest_stops
    )
    return stops, consistent


def fetch_rest_stops_by_hike_id(
    hike_id: str,
    hikes: List["Hike"],
    rest_stops: List["RestStop"],
) -> Tuple[List["RestStop"], bool]:
    """Look up a hike by id, then fetch its rest stops.

    Returns an empty list together with ``False`` when the hike id is unknown.
    """
    hike = build_hike_index(hikes).get(hike_id)
    if hike is None:
        return [], False
    return fetch_rest_stops_for_hike(hike, rest_stops)


def verify_rest_stop_link(
    hike: "Hike",
    rest_stop: "RestStop",
) -> bool:
    """Return True when the rest stop belongs to the hike range."""
    return 0.0 <= rest_stop.distance_from_start_km <= hike.distance_km


def main() -> None:
    hikes = [
        make_hike("H1", "Valley Loop", "North Region", 12.0, "easy"),
        make_hike("H2", "Summit Route", "South Region", 25.0, "hard"),
    ]
    rest_stops = [
        make_rest_stop("R1", "Meadow", 400.0, 3.0),
        make_rest_stop("R2", "Ridge", 900.0, 7.0),
        make_rest_stop("R3", "Lakeside", 300.0, 5.0),
        make_rest_stop("R4", "Peak Camp", 1500.0, 20.0),
    ]

    hike_id = "H1"
    stops, consistent = fetch_rest_stops_by_hike_id(hike_id, hikes, rest_stops)
    print(f"Hike {hike_id}: {len(stops)} rest stops, link consistent: {consistent}")

    missing_id = "H9"
    _, ok = fetch_rest_stops_by_hike_id(missing_id, hikes, rest_stops)
    print(f"Unknown hike {missing_id}: link consistent: {ok}")


if __name__ == "__main__":
    main()
