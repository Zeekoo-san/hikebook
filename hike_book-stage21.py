# === Stage 21: Аномальные значения ===
# Project: HikeBook
import math


def mean(values):
    if not values:
        return 0.0
    return sum(values) / len(values)


def median(values):
    ordered = sorted(values)
    n = len(ordered)
    if n == 0:
        return 0.0
    if n % 2 == 1:
        return ordered[n // 2]
    return (ordered[n // 2 - 1] + ordered[n // 2]) / 2.0


def standard_deviation(values):
    if len(values) < 2:
        return 0.0
    average = mean(values)
    variance = sum((value - average) ** 2 for value in values) / len(values)
    return math.sqrt(variance)


def outlier_threshold(values, k=3.0):
    if len(values) < 2:
        return None
    average = mean(values)
    spread = standard_deviation(values)
    if spread == 0:
        return None
    lower = average - k * spread
    upper = average + k * spread
    return lower, upper


def detect_anomalies(values, field="distance", k=3.0):
    filtered = [value for value in values if isinstance(value, (int, float))]
    if len(filtered) < 2:
        return []
    lower, upper = outlier_threshold(filtered, k)
    anomalies = []
    for item, value in zip(values, filtered):
        if value < lower or value > upper:
            anomalies.append((item, field, value))
    return anomalies
