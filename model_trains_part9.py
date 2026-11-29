# === Stage 9: Текстовый поиск ===
# Project: ModelTrains
import re


def highlight(text, matches):
    """Подсвечивает в строке все вхождения любого из matches."""
    if not matches:
        return text
    result = text
    for needle in matches:
        if not needle:
            continue
        pattern = re.escape(needle)
        result = re.sub(
            pattern,
            lambda m, m=m: "\033[1;33m" + m.group(0) + "\033[0m",
            result,
            flags=re.IGNORECASE,
        )
    return result


def search_trains(trains, query):
    """Ищет составы по текстовому полю «состав» без учёта регистра."""
    query = query.strip().lower()
    if not query:
        return []
    matches = [t for t in trains if query in t["состав"].lower()]
    return matches


def format_train(train):
    """Формирует строку вывода для одного состава с подсветкой."""
    line = (
        f"Название: {highlight(train['состав'], [train['состав']])} | "
        f"Масштаб: {train['масштаб']} | "
        f"Вагонов: {train['вагонов']} | "
        f"Депо: {train['депо']}"
    )
    return line


def print_search_results(trains, query):
    """Выводит результаты поиска по составам с подсветкой совпадений."""
    matches = search_trains(trains, query)
    if not matches:
        print("Ничего не найдено.")
        return
    print(f"Найдено совпадений по запросу «{query}»: {len(matches)}")
    for train in matches:
        print(format_train(train))
    print()


if __name__ == "__main__":
    trains = [
        {"состав": "Экспресс Москва", "масштаб": "1:87", "вагонов": 12, "депо": "Центральное"},
        {"состав": "Пригородный Владивосток", "масштаб": "1:87", "вагонов": 6, "депо": "Восточное"},
        {"состав": "Ласточка Санкт-Петербург", "масштаб": "1:160", "вагонов": 4, "депо": "Северное"},
    ]
    search_trains(trains, "москва")
    search_trains(trains, "ВЛАДИВОСТОК")
    search_trains(trains, "не существует")
