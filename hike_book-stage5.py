# === Stage 5: Удаление и восстановление ===
# Project: HikeBook
from __future__ import annotations


class HikeDeletionError(Exception):
    """Raised when a hike cannot be removed."""


class Hike:
    def __init__(self, hike_id: str, name: str, region: str,
                 distance_km: float, difficulty: str):
        self.hike_id = hike_id
        self.name = name
        self.region = region
        self.distance_km = distance_km
        self.difficulty = difficulty
        self.deleted = False

    def soft_delete(self) -> None:
        """Mark the hike as deleted without removing its data."""
        if self.deleted:
            raise HikeDeletionError(f"Hike {self.hike_id} is already deleted")
        self.deleted = True

    def restore(self) -> None:
        """Undo a previous soft deletion."""
        if not self.deleted:
            raise HikeDeletionError(f"Hike {self.hike_id} is not deleted")
        self.deleted = False

    def __repr__(self) -> str:
        status = "DELETED" if self.deleted else "ACTIVE"
        return f"Hike(id={self.hike_id!r}, name={self.name!r}, " \
               f"status={status})"


class HikeCollection:
    def __init__(self):
        self._by_id: dict[str, Hike] = {}

    def add(self, hike: Hike) -> None:
        if hike.hike_id in self._by_id:
            raise HikeDeletionError(
                f"Hike {hike.hike_id} already exists in collection")
        self._by_id[hike.hike_id] = hike

    def get(self, hike_id: str) -> Hike | None:
        return self._by_id.get(hike_id)

    def active(self) -> list[Hike]:
        return [h for h in self._by_id.values() if not h.deleted]

    def deleted(self) -> list[Hike]:
        return [h for h in self._by_id.values() if h.deleted]

    def soft_delete(self, hike_id: str) -> None:
        hike = self.get(hike_id)
        if hike is None:
            raise HikeDeletionError(f"Hike {hike_id} not found")
        hike.soft_delete()

    def restore(self, hike_id: str) -> None:
        hike = self.get(hike_id)
        if hike is None:
            raise HikeDeletionError(f"Hike {hike_id} not found")
        hike.restore()

    def remove(self, hike_id: str) -> None:
        """Permanently remove a hike, restoring it first if soft-deleted."""
        hike = self.get(hike_id)
        if hike is None:
            raise HikeDeletionError(f"Hike {hike_id} not found")
        hike.restore()
        del self._by_id[hike_id]

    def __len__(self) -> int:
        return len(self._by_id)

    def __contains__(self, hike_id: str) -> bool:
        return hike_id in self._by_id
