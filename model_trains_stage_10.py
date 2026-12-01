# === Stage 10: Поиск по нескольким словам ===
# Project: ModelTrains
def parse_query(query):
    query = query.strip().lower()
    if not query:
        return [], []
    tokens = query.split()
    include = []
    exclude = []
    for token in tokens:
        if token.startswith('-'):
            exclude.append(token[1:].strip().lower())
        else:
            include.append(token.lower())
    return include, exclude


def matches(item, keywords, exclude):
    text = item.get_text().lower()
    for kw in keywords:
        if kw not in text:
            return False
    for ex in exclude:
        if ex in text:
            return False
    return True


class Train:
    def __init__(self, name, scale, wagons, depot):
        self.name = name
        self.scale = scale
        self.wagons = wagons
        self.depot = depot

    def get_text(self):
        return f"{self.name} {self.scale} {self.wagons} {self.depot}"


def search_trains(trains, query):
    include, exclude = parse_query(query)
    results = []
    for train in trains:
        if matches(train, include, exclude):
            results.append(train)
    return results


if __name__ == "__main__":
    sample = [
        Train("Паровоз", "1:87", 4, "Депо Москва"),
        Train("Электропоезд", "1:900", 6, "Депо Санкт-Петербург"),
        Train("Дизель", "1:160", 3, "Депо Москва"),
    ]
    print(search_trains(sample, "паровоз"))
    print(search_trains(sample, "депо -сaint"))
    print(search_trains(sample, "электропоезд -санкт"))
