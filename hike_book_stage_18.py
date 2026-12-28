# === Stage 18: Время в пути ===
# Project: HikeBook
"""HikeBook stage 18: estimate hiking time from distance and elevation gain.

Estimates the total hiking time for a single leg of a route using a simple
model: walking time plus extra time for climbing, with a small rest allowance.
"""

# Average walking speed on flat terrain (km per hour).
FLAT_SPEED_KM_PER_HOUR = 4.0

# Extra time added per metre of elevation gain (seconds per metre).
CLIMBING_TIME_PER_METRE_SECONDS = 0.012

# Rest allowance for a short break (seconds), applied when the leg is long.
REST_SECONDS = 600


def _elevation_penalty_metres(elevation_gain_metres):
    """Return the additional time (seconds) needed to cover the gain."""
    if elevation_gain_metres <= 0:
        return 0.0
    return elevation_gain_metres * CLIMBING_TIME_PER_METRE_SECONDS


def estimate_leg_time(distance_km, elevation_gain_metres=0.0):
    """Estimate the hiking time for a single leg.

    Parameters
    ----------
    distance_km : float
        Length of the leg in kilometres (must be positive).
    elevation_gain_metres : float, optional
        Total ascent in metres (defaults to 0).

    Returns
    -------
    dict
        Mapping with the estimated time in hours and minutes.
    """
    if distance_km <= 0:
        raise ValueError("distance_km must be positive")

    base_seconds = (distance_km / FLAT_SPEED_KM_PER_HOUR) * 3600.0
    climb_seconds = _elevation_penalty_metres(elevation_gain_metres)
    total_seconds = base_seconds + climb_seconds + REST_SECONDS

    hours = total_seconds / 3600.0
    minutes = total_seconds / 60.0

    return {"hours": hours, "minutes": minutes}


def format_leg_time(estimated):
    """Format an estimated-leg dictionary as a readable string."""
    return "{:.1f} h {:.0f} min".format(estimated["hours"], estimated["minutes"])


if __name__ == "__main__":
    sample = estimate_leg_time(8.5, 500.0)
    print("Estimated leg time:", format_leg_time(sample))
