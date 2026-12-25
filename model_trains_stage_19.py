# === Stage 19: Смена статуса ===
# Project: ModelTrains
from __future__ import annotations

ALLOWED_TRANSITIONS = {
    "active": {"completed", "cancelled"},
    "completed": {"cancelled"},
    "cancelled": set(),
}

VALID_STATUSES = frozenset(ALLOWED_TRANSITIONS.keys())


class Train:
    def __init__(self, name: str, scale: str, wagons: int, depot: str):
        self.name = name
        self.scale = scale
        self.wagons = wagons
        self.depot = depot
        self.status = "active"
        self.history = []

    def set_status(self, new_status: str, reason: str) -> None:
        if new_status not in VALID_STATUSES:
            raise ValueError(f"Недопустимый статус: {new_status}")
        if new_status == self.status:
            raise ValueError("Переход в тот же статус не разрешён")
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, set()):
            raise ValueError(
                f"Недопустимый переход из '{self.status}' в '{new_status}'"
            )
        self.status = new_status
        self.history.append((self.status, new_status, reason))

    def __repr__(self) -> str:
        return (
            f"Train(name={self.name!r}, status={self.status!r}, "
            f"history={self.history!r})"
        )


if __name__ == "__main__":
    train = Train("Экспресс-1", "1:87", 12, "Депо-1")
    train.set_status("completed", "Доставка завершена")
    train.set_status("cancelled", "Отменено по требованию клиента")
    print(train)
