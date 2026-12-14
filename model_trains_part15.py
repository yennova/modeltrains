# === Stage 15: Слияние записей ===
# Project: ModelTrains
def merge_records(record_a, record_b):
    """Объединяет две записи «состав» с выбором победителя для каждого поля.

    Каждая запись — либо dict, либо объект с атрибутами. Поля выбираются
    по ключу/атрибуту "winner"; для остальных полей берётся значение из
    первой записи.
    """
    def winner(a, b, key, getter):
        if key not in a or key not in b:
            return getter(a) if key in a else getter(b)
        if a[key] == b[key]:
            return a[key]
        return b[key] if a[key] is None else a[key]

    def getter(record):
        if isinstance(record, dict):
            return record.get
        return getattr

    fields = ["название", "масштаб", "число вагонов", "депо"]
    merged = {}
    for field in fields:
        merged[field] = winner(record_a, record_b, field, getter)
    return merged


def merge_records_with_keys(record_a, record_b, keys):
    """Объединяет две записи «состав», выбирая победителя только для указанных ключей.

    Остальные поля берутся из первой записи. Ключи могут быть как строками
    (для dict), так и функциями-геттерами (для объектов).
    """
    def pick(record, key):
        if isinstance(record, dict):
            return record.get(key)
        if callable(key):
            return key(record)
        return getattr(record, key)

    def choose(a_value, b_value, key):
        if a_value is None:
            return b_value
        if b_value is None:
            return a_value
        return b_value

    merged = {}
    for field in ["название", "масштаб", "число вагонов", "депо"]:
        if field in keys:
            merged[field] = choose(
                pick(record_a, keys[field]),
                pick(record_b, keys[field]),
                keys[field],
            )
        else:
            merged[field] = pick(record_a, field)
    return merged


if __name__ == "__main__":
    a = {"название": "Скорый", "масштаб": 1, "число вагонов": 10, "депо": "A"}
    b = {"название": None, "масштаб": 2, "число вагонов": None, "депо": "B"}
    print(merge_records(a, b))
    print(merge_records_with_keys(a, b, {"название": "название"}))
