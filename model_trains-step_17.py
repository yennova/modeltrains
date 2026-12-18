# === Stage 17: Избранное ===
# Project: ModelTrains
from dataclasses import dataclass, field
from typing import Dict, List, Set


@dataclass
class Favorite:
    entity_id: str
    label: str = ""

    def __post_init__(self):
        if not self.label:
            self.label = self.entity_id


class FavoritesRegistry:
    def __init__(self):
        self._selected: Set[str] = set()
        self._items: Dict[str, Favorite] = {}

    def is_favorite(self, entity_id: str) -> bool:
        return entity_id in self._selected

    def toggle_favorite(self, entity_id: str, label: str = "") -> bool:
        item = self._items.get(entity_id)
        if item is None:
            item = Favorite(entity_id, label)
            self._items[entity_id] = item
        was_selected = entity_id in self._selected
        if was_selected:
            self._selected.discard(entity_id)
        else:
            self._selected.add(entity_id)
        if not label:
            item.label = entity_id
        return was_selected

    def set_favorite_label(self, entity_id: str, label: str) -> None:
        if entity_id in self._selected:
            self._items[entity_id].label = label

    def remove_favorite(self, entity_id: str) -> None:
        self._selected.discard(entity_id)
        self._items.pop(entity_id, None)

    def selected_ids(self) -> List[str]:
        return sorted(self._selected)

    def favorites(self) -> List[Favorite]:
        return [self._items[k] for k in self.selected_ids()]

    def __len__(self) -> int:
        return len(self._selected)


def collect_favorites(compositions) -> FavoritesRegistry:
    registry = FavoritesRegistry()
    for composition in compositions:
        registry.toggle_favorite(composition.id, composition.name)
    return registry


def format_favorite_lines(registry: FavoritesRegistry) -> List[str]:
    if not registry:
        return ["Избранных составов: нет"]
    lines = ["Избранные составы:"]
    for favorite in registry.favorites():
        lines.append(f"  • {favorite.label} (id={favorite.entity_id})")
    return lines
