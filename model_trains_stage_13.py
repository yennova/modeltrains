# === Stage 13: Быстрые фильтры ===
# Project: ModelTrains
from datetime import datetime, timedelta

DAY = 24 * 60 * 60


def _now():
    return datetime.now()


def today_filter(records, start=None, end=None):
    start = start or _now().replace(hour=0, minute=0, second=0, microsecond=0)
    end = end or _now().replace(hour=23, minute=59, second=59, microsecond=0)
    return [r for r in records if start <= r["timestamp"] <= end]


def this_week_filter(records, start=None, end=None):
    start = start or _now()
    end = end or _now()
    monday = start - timedelta(days=start.weekday())
    monday = monday.replace(hour=0, minute=0, second=0, microsecond=0)
    sunday = monday + timedelta(days=6, hours=23, minutes=59, seconds=59)
    return [r for r in records if monday <= r["timestamp"] <= sunday]


def overdue_filter(records, start=None, end=None):
    start = start or _now()
    end = end or _now()
    return [r for r in records if r["timestamp"] < start and end <= r["due"] and r["due"] <= end]


def quick_filters(records, kind="schedules"):
    if kind == "today":
        return today_filter(records)
    if kind == "this_week":
        return this_week_filter(records)
    if kind == "overdue":
        return overdue_filter(records)
    raise ValueError(f"unknown filter kind: {kind!r}")


def add_day(record, days=1):
    return dict(record, timestamp=record["timestamp"] + timedelta(days=days))


def move_due(record, days=1):
    return dict(record, due=record["due"] + timedelta(days=days))


def shift_all(records, days=1):
    return [add_day(r, days) for r in records]
