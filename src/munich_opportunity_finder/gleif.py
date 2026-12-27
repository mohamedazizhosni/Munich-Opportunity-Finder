"""GLEIF lookups: legal identity and registered addresses of companies with an LEI.

This is evidence about a legal entity. It says nothing about where interns work or
whether the company is hiring.
"""

from dataclasses import dataclass
import re
from typing import Any

from .api_client import ApiClient, ApiHttpError, ApiResponse
from .pagination import Page, collect_numbered_pages
from .structured_data import (
    StructuredDataError,
    optional_object,
    optional_text,
    required_objects,
    required_text,
)


PAGE_SIZE = 100
_LEI = re.compile(r"[A-Z0-9]{18}[0-9]{2}")


@dataclass(frozen=True)
class Address:
    lines: tuple[str, ...]
    postal_code: str | None
    city: str | None
    region: str | None
    country: str | None


@dataclass(frozen=True)
class LegalEntity:
    lei: str
    legal_name: str
    entity_status: str | None
    registration_status: str | None
    legal_address: Address | None
    headquarters_address: Address | None
    jurisdiction: str | None
    registration_authority_id: str | None
    source_url: str
    acquired_at: str


@dataclass(frozen=True)
class NameSearch:
    """responses holds the raw pages so a caller can preserve them."""

    entities: list[LegalEntity]
    truncated: bool
    responses: list[ApiResponse]


def search_by_name(
    client: ApiClient, base_url: str, name: str, *, country: str | None, max_pages: int
) -> NameSearch:
    """Find entities whose legal name contains the words in name."""
    # GLEIF treats a comma as OR, which would widen the search.
    query = " ".join(name.replace(",", " ").split())
    if not query:
        raise ValueError("name cannot be blank")
    params: dict[str, str | int] = {"filter[entity.legalName]": query, "page[size]": PAGE_SIZE}
    if country is not None:
        params["filter[entity.legalAddress.country]"] = country
    responses: list[ApiResponse] = []

    def fetch(number: int) -> Page:
        response = client.get_json(f"{base_url}/lei-records", {**params, "page[number]": number})
        responses.append(response)
        return parse_page(response, number)

    result = collect_numbered_pages(fetch, max_pages)
    return NameSearch(result.items, result.truncated, responses)


def get_by_lei(client: ApiClient, base_url: str, lei: str) -> LegalEntity | None:
    """Look up one LEI. None means GLEIF has no such record."""
    lei = lei.strip().upper()
    if not _LEI.fullmatch(lei):
        raise ValueError("An LEI has 18 letters or digits followed by 2 digits")
    try:
        response = client.get_json(f"{base_url}/lei-records/{lei}")
    except ApiHttpError as error:
        if error.status == 404:
            return None
        raise
    record = optional_object(response.body, "data") if isinstance(response.body, dict) else None
    if record is None:
        raise StructuredDataError("data is not an object")
    return parse_entity(record, response)


def parse_page(response: ApiResponse, expected_page: int) -> Page:
    records = required_objects(response.body, "data")
    paging = optional_object(response.body, "meta", "pagination") or {}
    current, last = paging.get("currentPage"), paging.get("lastPage")
    if type(current) is not int or type(last) is not int:
        raise StructuredDataError("meta.pagination has no page numbers")
    if current != expected_page:
        raise StructuredDataError(f"Asked for page {expected_page} but received {current}")
    return Page([parse_entity(r, response) for r in records], has_next=current < last)


def parse_entity(record: dict[str, Any], response: ApiResponse) -> LegalEntity:
    entity = optional_object(record, "attributes", "entity")
    if entity is None:
        raise StructuredDataError("attributes.entity is missing")
    return LegalEntity(
        lei=required_text(record, "attributes", "lei"),
        legal_name=required_text(entity, "legalName", "name"),
        entity_status=optional_text(entity, "status"),
        registration_status=optional_text(record, "attributes", "registration", "status"),
        legal_address=_parse_address(entity, "legalAddress"),
        headquarters_address=_parse_address(entity, "headquartersAddress"),
        jurisdiction=optional_text(entity, "jurisdiction"),
        registration_authority_id=optional_text(entity, "registeredAt", "id"),
        source_url=optional_text(record, "links", "self") or response.url,
        acquired_at=response.acquired_at,
    )


def _parse_address(entity: dict[str, Any], key: str) -> Address | None:
    address = optional_object(entity, key)
    if address is None:
        return None
    lines = address.get("addressLines") or []
    if not isinstance(lines, list) or not all(isinstance(line, str) for line in lines):
        raise StructuredDataError(f"{key}.addressLines is not a list of text")
    return Address(
        lines=tuple(lines),
        postal_code=optional_text(address, "postalCode"),
        city=optional_text(address, "city"),
        region=optional_text(address, "region"),
        country=optional_text(address, "country"),
    )
