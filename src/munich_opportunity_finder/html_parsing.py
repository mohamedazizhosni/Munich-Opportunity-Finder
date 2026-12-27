"""Extract employer records from one known HTML directory layout.

This module only reads markup. It sends no requests, writes no files and does not
clean up business meaning (for example, it keeps both "Munich" and "München").
The layout it understands is described in docs/html_parsing.md.
"""

from dataclasses import dataclass
from typing import Literal
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup, Tag


DIRECTORY_SELECTOR = "section.employer-directory"
CARD_SELECTOR = "article.employer-card"
NO_RESULTS_SELECTOR = ".no-results"

IssueReason = Literal["missing_required", "unusable_url", "ambiguous_structure"]


class HtmlStructureError(ValueError):
    """The document as a whole is not the directory page we expected."""


@dataclass(frozen=True)
class EmployerRecord:
    """Values as published. None means the page did not give a usable value."""

    source_record_id: str | None
    employer_name: str
    description: str | None
    location: str | None
    website_url: str | None
    career_url: str | None
    industry: str | None
    source_url: str


@dataclass(frozen=True)
class ParseIssue:
    """A problem with one field. card_number is the 1-based position on the page."""

    card_number: int
    source_record_id: str | None
    field: str
    reason: IssueReason
    source_url: str


@dataclass(frozen=True)
class ParseResult:
    records: list[EmployerRecord]
    issues: list[ParseIssue]


def parse_employer_directory(html: str | bytes, source_url: str) -> ParseResult:
    """Parse every employer card, in page order, keeping duplicates.

    Raises ValueError for an unusable source_url and HtmlStructureError when the
    document is empty or is not a directory page. A card without a name produces
    an issue instead of a record.
    """
    soup = _load_document(html, source_url)
    directory = soup.select_one(DIRECTORY_SELECTOR)
    if directory is None:
        raise HtmlStructureError(f"No {DIRECTORY_SELECTOR} found")

    cards = directory.select(CARD_SELECTOR)
    if not cards and directory.select_one(NO_RESULTS_SELECTOR) is None:
        # A silent empty list would hide a site redesign.
        raise HtmlStructureError("Directory has neither cards nor a no-results notice")

    base_url = _document_base_url(soup, source_url)
    records: list[EmployerRecord] = []
    issues: list[ParseIssue] = []
    for number, card in enumerate(cards, start=1):
        record, card_issues = _parse_card(card, number, base_url, source_url)
        if record is not None:
            records.append(record)
        issues.extend(card_issues)
    return ParseResult(records, issues)


def _load_document(html: str | bytes, source_url: str) -> BeautifulSoup:
    if _resolve_http_url(source_url, source_url) is None:
        raise ValueError("source_url must be an absolute http(s) URL")
    if not html.strip():
        raise HtmlStructureError("Document is empty")
    soup = BeautifulSoup(html, "lxml")
    # Without this, "Garching<br>Germany" would become "GarchingGermany".
    for line_break in soup.find_all("br"):
        line_break.replace_with(" ")
    return soup


def _document_base_url(soup: BeautifulSoup, source_url: str) -> str:
    """Honor <base href>, which browsers use when resolving relative links."""
    base = soup.select_one("base[href]")
    if base is None:
        return source_url
    return _resolve_http_url(str(base["href"]).strip(), source_url) or source_url


def _parse_card(
    card: Tag, number: int, base_url: str, source_url: str
) -> tuple[EmployerRecord | None, list[ParseIssue]]:
    record_id = str(card.get("data-employer-id", "")).strip() or None
    issues: list[ParseIssue] = []

    def report(field: str, reason: IssueReason) -> None:
        issues.append(ParseIssue(number, record_id, field, reason, source_url))

    def text(field: str, selector: str) -> str | None:
        element = _find_in_card(card, selector)
        if element is None:
            return None
        if element.select_one(CARD_SELECTOR) is not None:
            # A missing closing tag made this element swallow the next employer.
            report(field, "ambiguous_structure")
            return None
        return _clean_text(element)

    def link(field: str, selector: str) -> str | None:
        element = _find_in_card(card, selector)
        href = str(element.get("href", "")).strip() if element else ""
        if not href:
            return None
        url = _resolve_http_url(href, base_url)
        if url is None:
            report(field, "unusable_url")
        return url

    name = text("employer_name", ".employer-name")
    if name is None:
        if not issues:
            report("employer_name", "missing_required")
        return None, issues

    record = EmployerRecord(
        source_record_id=record_id,
        employer_name=name,
        description=text("description", ".employer-description"),
        location=text("location", ".employer-location"),
        website_url=link("website_url", "a.employer-website"),
        career_url=link("career_url", "a.employer-careers"),
        industry=text("industry", ".employer-industry"),
        source_url=source_url,
    )
    return record, issues


def _find_in_card(card: Tag, selector: str) -> Tag | None:
    """Return the first match that belongs to this card, not to a nested one.

    Malformed HTML can nest the next employer inside this card. A plain
    card.select_one() would then assign that employer's values to this one.
    """
    for element in card.select(selector):
        closest_card = element.find_parent("article", class_="employer-card")
        if closest_card is card:
            return element
    return None


def _clean_text(element: Tag) -> str | None:
    """Collapse whitespace, including non-breaking spaces. Blank becomes None."""
    return " ".join(element.get_text().split()) or None


def _resolve_http_url(href: str, base_url: str) -> str | None:
    """Return an absolute http(s) URL, or None for anything else.

    Fragment-only links such as "#" are placeholders that point back to the page.
    """
    if href.startswith("#"):
        return None
    try:
        own = urlsplit(href)
        if own.scheme and not own.hostname:
            # urljoin would turn a bare "https://" into the page's own address.
            return None
        url = urljoin(base_url, href)
        parts = urlsplit(url)
    except ValueError:
        return None
    return url if parts.scheme in {"http", "https"} and parts.hostname else None


def parse_employer_table(html: str | bytes, source_url: str) -> ParseResult:
    """B02 exercise: extract employers from table.employer-table.

    See "Your implementation task" in docs/html_parsing.md for the rules, the
    suggested steps and the tests that check your work.
    """
    raise NotImplementedError("B02 exercise: implement parse_employer_table")
