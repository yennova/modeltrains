# === Stage 14: Поиск дубликатов ===
# Project: ModelTrains
import math
import unicodedata


def normalize_train(name, scale, wagons, depot):
    cleaned = lambda value: unicodedata.normalize(
        "NFC", value.strip().lower()
    )
    return (
        cleaned(name),
        cleaned(str(scale)),
        cleaned(str(wagons)),
        cleaned(depot),
    )


def canonical_key(train):
    return normalize_train(
        train.name, train.scale, train.wagons, train.depot
    )


def is_duplicate(candidate, reference):
    return canonical_key(candidate) == canonical_key(reference)


def find_duplicate_trains(trains):
    seen = {}
    duplicates = []
    for train in trains:
        key = canonical_key(train)
        if key in seen:
            duplicates.append((train, seen[key]))
        else:
            seen[key] = train
    return duplicates


def remove_duplicate_trains(trains):
    seen = set()
    unique = []
    for train in trains:
        key = canonical_key(train)
        if key not in seen:
            seen.add(key)
            unique.append(train)
    return unique
