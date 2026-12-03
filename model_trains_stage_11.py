# === Stage 11: Теги ===
# Project: ModelTrains
class Tag:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return isinstance(other, Tag) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

    def __repr__(self):
        return f"Tag({self.name!r})"


class Train:
    def __init__(self, name, scale, num_cars, depot):
        self.name = name
        self.scale = scale
        self.num_cars = num_cars
        self.depot = depot
        self._tags = set()

    def add_tag(self, tag):
        if not isinstance(tag, Tag):
            raise TypeError("Тег должен быть объектом Tag")
        if tag.name in (t.name for t in self._tags):
            return
        self._tags.add(tag)

    def remove_tag(self, tag):
        if isinstance(tag, Tag):
            tag = Tag(tag.name)
        for existing in self._tags:
            if existing.name == tag.name:
                self._tags.discard(existing)
                return True
        return False

    def get_tag(self, tag):
        if isinstance(tag, Tag):
            tag = Tag(tag.name)
        for existing in self._tags:
            if existing.name == tag.name:
                return existing
        return None

    def has_tag(self, tag):
        if isinstance(tag, Tag):
            tag = Tag(tag.name)
        return any(t.name == tag.name for t in self._tags)

    def search_by_tag(self, tag_name):
        tag = Tag(tag_name)
        return [t for t in self._tags if t.name == tag.name]

    def tags(self):
        return list(self._tags)

    def __repr__(self):
        return f"Train(name={self.name!r}, scale={self.scale}, num_cars={self.num_cars}, depot={self.depot!r}, tags={[t.name for t in self._tags]})"
