"""Safe access to JSON and XML from outside sources. No network, no business rules.

A missing optional value becomes None. A value of the wrong type means the source
changed its contract, so it raises StructuredDataError instead of passing as missing.
"""

from typing import Any

from lxml import etree


class StructuredDataError(ValueError):
    """The response could be read but does not have the expected structure."""


def optional_object(data: dict[str, Any], *path: str) -> dict[str, Any] | None:
    """Follow nested keys. Return None if any step is absent or null."""
    current: Any = data
    for depth, key in enumerate(path, start=1):
        current = current.get(key)
        if current is None:
            return None
        if not isinstance(current, dict):
            raise StructuredDataError(f"{'.'.join(path[:depth])} is not an object")
    return current


def optional_text(data: dict[str, Any], *path: str) -> str | None:
    """Read nested text. Blank text counts as missing."""
    parent = optional_object(data, *path[:-1])
    value = parent.get(path[-1]) if parent is not None else None
    if value is None:
        return None
    if not isinstance(value, str):
        raise StructuredDataError(f"{'.'.join(path)} is not text")
    return value.strip() or None


def required_text(data: dict[str, Any], *path: str) -> str:
    value = optional_text(data, *path)
    if value is None:
        raise StructuredDataError(f"{'.'.join(path)} is missing")
    return value


def required_objects(data: Any, key: str) -> list[dict[str, Any]]:
    """Read a list of records. An empty list is valid, a missing one is not."""
    records = data.get(key) if isinstance(data, dict) else None
    if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
        raise StructuredDataError(f"{key} is not a list of objects")
    return records


def parse_xml(content: bytes) -> etree._Element:
    """Parse XML strictly. Entities are not expanded and nothing is downloaded."""
    parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
    try:
        return etree.fromstring(content, parser)
    except etree.XMLSyntaxError as error:
        raise StructuredDataError(f"Malformed XML: {error.msg}") from None
