# === Stage 13: Слияние записей ===
# Project: HikeBook
from __future__ import annotations


def _to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _to_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _pick_str(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if a == b:
        return a
    return a


def _pick_float(a, b):
    fa = _to_float(a)
    fb = _to_float(b)
    if fa is not None:
        return fa
    if fb is not None:
        return fb
    return None


def _pick_int(a, b):
    ia = _to_int(a)
    ib = _to_int(b)
    if ia is not None:
        return ia
    if ib is not None:
        return ib
    return None


def _pick_bool(a, b):
    if a is not None:
        return a
    if b is not None:
        return b
    return None


def merge_hikes(a, b):
    return {
        "name": _pick_str(a.get("name"), b.get("name")),
        "region": _pick_str(a.get("region"), b.get("region")),
        "difficulty": _pick_str(a.get("difficulty"), b.get("difficulty")),
        "distance": _pick_float(a.get("distance"), b.get("distance")),
        "duration": _pick_float(a.get("duration"), b.get("duration")),
        "season": _pick_str(a.get("season"), b.get("season")),
        "level": _pick_int(a.get("level"), b.get("level")),
        "rating": _pick_float(a.get("rating"), b.get("rating")),
        "done": _pick_bool(a.get("done"), b.get("done")),
        "tags": _pick_str(a.get("tags"), b.get("tags")),
    }


def merge_hikes_or_none(a, b):
    if a is None or b is None:
        return None
    return merge_hikes(a, b)


def merge_hikes_best(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if _to_float(a.get("rating")) is None:
        return b
    if _to_float(b.get("rating")) is None:
        return a
    if _to_float(a.get("distance")) is None:
        return b
    if _to_float(b.get("distance")) is None:
        return a
    return a if _to_float(a.get("rating")) >= _to_float(b.get("rating")) else b
