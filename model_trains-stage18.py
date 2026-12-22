# === Stage 18: Статусы записей ===
# Project: ModelTrains
STATUS_NEW = "новый"
STATUS_PLANNED = "запланирован"
STATUS_READY = "готов"
STATUS_IN_TRANSIT = "в рейсе"
STATUS_IN_DEPOT = "в депо"
STATUS_MAINTENANCE = "на техобслуживании"
STATUS_OUT_OF_SERVICE = "выведен из эксплуатации"

TRANSITIONS = {
    STATUS_NEW: {STATUS_PLANNED, STATUS_MAINTENANCE},
    STATUS_PLANNED: {STATUS_READY, STATUS_MAINTENANCE},
    STATUS_READY: {STATUS_IN_TRANSIT, STATUS_IN_DEPOT, STATUS_MAINTENANCE},
    STATUS_IN_TRANSIT: {STATUS_IN_DEPOT, STATUS_MAINTENANCE, STATUS_OUT_OF_SERVICE},
    STATUS_IN_DEPOT: {STATUS_READY, STATUS_MAINTENANCE},
    STATUS_MAINTENANCE: {STATUS_READY, STATUS_OUT_OF_SERVICE},
    STATUS_OUT_OF_SERVICE: set(),
}


def valid_transition(current, target):
    """Позволяет ли переход из текущего статуса в целевой."""
    return target in TRANSITIONS.get(current, set())


def transition_compositions(compositions, current, target):
    """Список составов, которые можно перевести из current в target."""
    return [c for c in compositions if c.status == current and valid_transition(current, target)]


def apply_transition(composition, target):
    """Применяет переход к составу, если он допустим. Возвращает True/False."""
    if valid_transition(composition.status, target):
        composition.status = target
        return True
    return False
