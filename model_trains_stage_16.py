# === Stage 16: Массовое обновление ===
# Project: ModelTrains
from __future__ import annotations


class Train:
    def __init__(self, name: str, scale: float, wagons: int, depot: str) -> None:
        self.name = name
        self.scale = scale
        self.wagons = wagons
        self.depot = depot

    def __repr__(self) -> str:
        return (
            f"Train(name={self.name!r}, scale={self.scale}, "
            f"wagons={self.wagons}, depot={self.depot!r})"
        )


class Section:
    def __init__(self, name: str, length: float, track: str) -> None:
        self.name = name
        self.length = length
        self.track = track


class Switch:
    def __init__(self, name: str, direction: str) -> None:
        self.name = name
        self.direction = direction


class Trip:
    def __init__(self, train: Train, section: Section, time: str) -> None:
        self.train = train
        self.section = section
        self.time = time


class Schedule:
    def __init__(self) -> None:
        self._trains: dict[str, Train] = {}
        self._sections: dict[str, Section] = {}
        self._switches: dict[str, Switch] = {}
        self._trips: list[Trip] = []

    def add_train(self, train: Train) -> None:
        self._trains[train.name] = train

    def add_section(self, section: Section) -> None:
        self._sections[section.name] = section

    def add_switch(self, switch: Switch) -> None:
        self._switches[switch.name] = switch

    def add_trip(self, trip: Trip) -> None:
        self._trips.append(trip)

    def get_trains(self) -> list[Train]:
        return list(self._trains.values())

    def get_sections(self) -> list[Section]:
        return list(self._sections.values())

    def get_switches(self) -> list[Switch]:
        return list(self._switches.values())

    def get_trips(self) -> list[Trip]:
        return list(self._trips)


def build_preview(
    trains: list[Train],
    match: str | None,
    replacements: list[tuple[str, ...]],
) -> list[dict]:
    preview = []
    for train in trains:
        if match is not None and match not in train.name:
            continue
        changed = False
        for old, new in replacements:
            if getattr(train, old, None) == new:
                changed = True
        if changed:
            preview.append(
                {
                    "name": train.name,
                    "changes": [
                        (old, new)
                        for old, new in replacements
                        if getattr(train, old, None) == new
                    ],
                }
            )
    return preview


def apply_changes(
    trains: list[Train],
    match: str | None,
    replacements: list[tuple[str, ...]],
) -> list[Train]:
    for train in trains:
        if match is not None and match not in train.name:
            continue
        for old, new in replacements:
            setattr(train, old, new)
    return trains


def preview_and_apply(
    schedule: Schedule,
    match: str | None,
    replacements: list[tuple[str, ...]],
) -> list[Train]:
    preview = build_preview(schedule.get_trains(), match, replacements)
    if preview:
        for item in preview:
            print(f"Состав {item['name']}:")
            for old, new in item["changes"]:
                print(f"  {old}: {old} -> {new}")
        answer = input("Применить изменения? (y/n): ")
        if answer.strip().lower() != "y":
            print("Изменения отменены.")
            return []
    apply_changes(schedule.get_trains(), match, replacements)
    print("Изменения применены.")
    return schedule.get_trains()
