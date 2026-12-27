"""Walk through result pages with a hard limit. Independent of any one API."""

from dataclasses import dataclass
from typing import Any, Callable

from .structured_data import StructuredDataError


@dataclass(frozen=True)
class Page:
    items: list[Any]
    has_next: bool


@dataclass(frozen=True)
class PagedItems:
    """truncated is True when max_pages stopped us before the last page."""

    items: list[Any]
    pages_read: int
    truncated: bool


def collect_numbered_pages(fetch_page: Callable[[int], Page], max_pages: int) -> PagedItems:
    """Read pages 1, 2, 3... until the source ends or max_pages is reached.

    A non-empty page identical to an earlier one means the server ignored the page
    number. Continuing would only add duplicates, so it raises StructuredDataError.
    """
    if max_pages < 1:
        raise ValueError("max_pages must be at least 1")
    items: list[Any] = []
    seen: list[list[Any]] = []
    for number in range(1, max_pages + 1):
        page = fetch_page(number)
        if page.items and page.items in seen:
            raise StructuredDataError(f"Page {number} repeats an earlier page")
        seen.append(page.items)
        items.extend(page.items)
        if not page.has_next:
            return PagedItems(items, number, truncated=False)
    return PagedItems(items, max_pages, truncated=True)


def collect_offset_pages(
    fetch_page: Callable[[int, int], list[Any]], limit: int, max_pages: int
) -> PagedItems:
    """B03.1 exercise: read an API that uses offset and limit, such as Lever.

    fetch_page(offset, limit) returns a plain list with no "next" information.
    See "Your implementation task" in docs/api_acquisition.md.
    """
    raise NotImplementedError("B03.1 exercise: implement collect_offset_pages")
