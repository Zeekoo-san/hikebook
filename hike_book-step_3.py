# === Stage 3: Хранилище в памяти ===
# Project: HikeBook
"""HikeBook in-memory storage for hikes."""

import uuid


class Hike:
    def __init__(self, name, region, distance, difficulty):
        self.id = str(uuid.uuid4())
        self.name = name
        self.region = region
        self.distance = distance
        self.difficulty = difficulty

    def __repr__(self):
        return f"Hike(id={self.id}, name={self.name!r})"


class HikeStore:
    def __init__(self):
        self._hikes = {}

    def add(self, hike):
        self._hikes[hike.id] = hike
        return hike

    def get(self, hike_id):
        return self._hikes.get(hike_id)

    def list(self):
        return list(self._hikes.values())
