# === Stage 15: Избранное ===
# Project: HikeBook
from abc import ABC, abstractmethod


class FavoriteManager(ABC):
    """Manages the list of favorite hikes."""

    @abstractmethod
    def is_favorite(self, hike_id: str) -> bool:
        """Return True if the hike is marked as favorite."""
        ...

    @abstractmethod
    def toggle_favorite(self, hike_id: str) -> None:
        """Toggle the favorite flag for the given hike."""
        ...

    @abstractmethod
    def favorite_list(self) -> list[str]:
        """Return the list of favorite hike identifiers."""
        ...


class InMemoryFavoriteManager(FavoriteManager):
    """A simple in-memory implementation of FavoriteManager."""

    def __init__(self) -> None:
        self._favorites: set[str] = set()

    def is_favorite(self, hike_id: str) -> bool:
        return hike_id in self._favorites

    def toggle_favorite(self, hike_id: str) -> None:
        if hike_id in self._favorites:
            self._favorites.discard(hike_id)
        else:
            self._favorites.add(hike_id)

    def favorite_list(self) -> list[str]:
        return sorted(self._favorites)
