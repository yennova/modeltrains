# === Stage 12: Постраничный вывод ===
# Project: ModelTrains
from typing import Iterable, List, Optional

PAGE_SIZE_DEFAULT = 20


class Pagination:
    def __init__(self, page: int = 1, page_size: int = PAGE_SIZE_DEFAULT) -> None:
        if page < 1:
            raise ValueError("page должен быть не меньше 1")
        if page_size < 1:
            raise ValueError("page_size должен быть не меньше 1")
        self.page = page
        self.page_size = page_size

    def total_pages(self, total: int) -> int:
        return (total + self.page_size - 1) // self.page_size

    def slice(self, items: Iterable) -> List:
        page_start = (self.page - 1) * self.page_size
        page_end = page_start + self.page_size
        return list(items)[page_start:page_end]

    def __repr__(self) -> str:
        return f"Pagination(page={self.page}, page_size={self.page_size})"


def parse_page_param(value: Optional[str]) -> int:
    if value is None:
        return 1
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"Неверный параметр страницы: {value!r}")
    return max(1, parsed)


def parse_page_size_param(value: Optional[str]) -> int:
    if value is None:
        return PAGE_SIZE_DEFAULT
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"Неверный параметр размера страницы: {value!r}")
    return max(1, parsed)


def paginate(
    items: Iterable,
    page: int = 1,
    page_size: int = PAGE_SIZE_DEFAULT,
) -> List:
    return Pagination(page, page_size).slice(items)
