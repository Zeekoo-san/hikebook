# === Stage 6: Связанная сущность ===
# Project: HikeBook
# HikeBook stage 6: camp stop entity and its registration.
# A camp stop links to a hike by hike identifier.

CAMP_STOP_FIELDS = ("name", "region", "distance_km", "elevation_m", "duration_min")


class CampStop:
    """A rest point on a hiking route."""

    def __init__(self, hike_id, name, region, distance_km, elevation_m, duration_min):
        self.hike_id = hike_id
        self.name = name
        self.region = region
        self.distance_km = distance_km
        self.elevation_m = elevation_m
        self.duration_min = duration_min

    def to_dict(self):
        return {
            "hike_id": self.hike_id,
            "name": self.name,
            "region": self.region,
            "distance_km": self.distance_km,
            "elevation_m": self.elevation_m,
            "duration_min": self.duration_min,
        }

    def __eq__(self, other):
        return isinstance(other, CampStop) and self.to_dict() == other.to_dict()

    def __repr__(self):
        return f"CampStop(hike_id={self.hike_id!r}, name={self.name!r})"


def add_camp_stop(camp_stops, hike_id, name, region, distance_km, elevation_m, duration_min):
    """Append a new camp stop and return it."""
    stop = CampStop(hike_id, name, region, distance_km, elevation_m, duration_min)
    camp_stops.append(stop)
    return stop


def get_camp_stop(camp_stops, hike_id, name):
    """Return the first camp stop matching hike id and name, else None."""
    for stop in camp_stops:
        if stop.hike_id == hike_id and stop.name == name:
            return stop
    return None


def get_camp_stops_for_hike(camp_stops, hike_id):
    """Return all camp stops belonging to a given hike."""
    return [stop for stop in camp_stops if stop.hike_id == hike_id]


def list_camp_stops(camp_stops):
    """Print a simple list of all registered camp stops."""
    if not camp_stops:
        print("No camp stops registered yet.")
        return
    for stop in camp_stops:
        print(stop)
