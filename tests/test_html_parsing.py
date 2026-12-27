"""Offline tests for the employer directory parser. All companies are fictional."""

from pathlib import Path
import socket

import pytest

from munich_opportunity_finder.html_parsing import (
    EmployerRecord,
    HtmlStructureError,
    ParseIssue,
    parse_employer_directory,
    parse_employer_table,
)


FIXTURES = Path(__file__).parent / "fixtures" / "html"
SOURCE_URL = "https://directory.example/munich/employers/"


@pytest.fixture(autouse=True)
def block_network(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("Parser tests must run offline")

    monkeypatch.setattr(socket.socket, "connect", refuse)


@pytest.fixture
def load_html():
    return lambda name: (FIXTURES / name).read_text(encoding="utf-8")


@pytest.fixture
def directory(load_html):
    return parse_employer_directory(load_html("employer_directory.html"), SOURCE_URL)


@pytest.fixture
def gaps(load_html):
    return parse_employer_directory(load_html("missing_fields.html"), SOURCE_URL)


@pytest.fixture
def malformed(load_html):
    return parse_employer_directory(load_html("malformed.html"), SOURCE_URL)


def by_id(result, record_id):
    return next(r for r in result.records if r.source_record_id == record_id)


def one_card(body, head=""):
    return (
        f"<html><head>{head}</head><body><section class='employer-directory'>"
        f"<article class='employer-card'><h2 class='employer-name'>Demo</h2>{body}"
        "</article></section></body></html>"
    )


# Successful extraction


def test_complete_card_fills_every_field(directory):
    assert directory.records[0] == EmployerRecord(
        source_record_id="demo-001",
        employer_name="Isarlicht Robotics GmbH",
        description="Builds warehouse robots, sensors & planning software.",
        location="München",
        website_url="https://isarlicht.example/",
        career_url="https://jobs.isarlicht.example/open?team=software&lang=en",
        industry="Robotics",
        source_url=SOURCE_URL,
    )


def test_cards_keep_page_order_and_duplicates(directory):
    ids = [record.source_record_id for record in directory.records]
    assert ids == ["demo-001", "demo-002", "demo-003", "demo-004", "demo-001"]
    assert directory.records[0] == directory.records[4]
    assert directory.issues == []


def test_nested_markup_yields_clean_text(directory):
    record = by_id(directory, "demo-003")
    assert record.employer_name == "Wiesnwerk Software"
    assert record.description == "Scheduling software. Used by event teams."
    assert record.location == "Unterföhring Bayern"


def test_unicode_and_entities_are_preserved(directory):
    record = by_id(directory, "demo-004")
    assert record.employer_name == "Müller & Söhne Größenmesstechnik KG"
    assert record.description == "Präzise Messgeräte für Straßen und Brücken – seit 1987."
    assert record.location == "Gräfelfing"
    assert record.career_url == "https://größenmesstechnik.example/karriere"


def test_bytes_use_the_encoding_declared_in_the_page():
    html = one_card(
        "<span class='employer-location'>München</span>",
        head="<meta charset='iso-8859-1'>",
    )
    result = parse_employer_directory(html.encode("iso-8859-1"), SOURCE_URL)
    assert result.records[0].location == "München"


def test_output_is_deterministic(load_html):
    html = load_html("malformed.html")
    first = parse_employer_directory(html, SOURCE_URL)
    assert all(parse_employer_directory(html, SOURCE_URL) == first for _ in range(5))


# URLs


@pytest.mark.parametrize(
    ("href", "expected"),
    [
        ("https://firm.example/a?b=1#jobs", "https://firm.example/a?b=1#jobs"),
        ("http://firm.example", "http://firm.example"),
        ("/jobs", "https://directory.example/jobs"),
        ("jobs", "https://directory.example/munich/employers/jobs"),
        ("../jobs", "https://directory.example/munich/jobs"),
        ("?id=7", "https://directory.example/munich/employers/?id=7"),
        ("//firm.example/de", "https://firm.example/de"),
    ],
)
def test_urls_are_resolved_against_the_source(href, expected):
    html = one_card(f"<a class='employer-careers' href='{href}'>Careers</a>")
    result = parse_employer_directory(html, SOURCE_URL)
    assert result.records[0].career_url == expected
    assert result.issues == []


def test_base_href_changes_relative_urls_but_not_provenance():
    html = one_card(
        "<a class='employer-website' href='firm'>Website</a>",
        head="<base href='/catalog/'>",
    )
    record = parse_employer_directory(html, SOURCE_URL).records[0]
    assert record.website_url == "https://directory.example/catalog/firm"
    assert record.source_url == SOURCE_URL


@pytest.mark.parametrize(
    "href", ["#", "javascript:void(0)", "mailto:jobs@firm.example", "https://", "http://["]
)
def test_unusable_url_is_none_and_reported(href):
    html = one_card(f"<a class='employer-website' href='{href}'>Website</a>")
    result = parse_employer_directory(html, SOURCE_URL)
    assert result.records[0].website_url is None
    assert result.issues == [
        ParseIssue(1, None, "website_url", "unusable_url", SOURCE_URL)
    ]


@pytest.mark.parametrize("source_url", ["", "/employers", "directory.example", "file:///a.html"])
def test_source_url_must_be_absolute_http(source_url):
    with pytest.raises(ValueError, match="source_url"):
        parse_employer_directory(one_card(""), source_url)


def test_source_url_is_kept_exactly_as_given():
    source_url = "HTTPS://directory.example/employers?"
    record = parse_employer_directory(one_card(""), source_url).records[0]
    assert record.source_url == source_url


# Missing data


@pytest.mark.parametrize(
    ("record_id", "field"),
    [
        ("gap-003", "description"),
        ("gap-004", "location"),
        ("gap-005", "website_url"),
        ("gap-006", "career_url"),
        (None, "industry"),
    ],
)
def test_missing_optional_field_is_none_without_an_issue(gaps, record_id, field):
    assert getattr(by_id(gaps, record_id), field) is None
    assert not [issue for issue in gaps.issues if issue.source_record_id == record_id]


def test_missing_or_blank_name_is_reported_instead_of_recorded(gaps):
    assert [i for i in gaps.issues if i.field == "employer_name"] == [
        ParseIssue(1, "gap-001", "employer_name", "missing_required", SOURCE_URL),
        ParseIssue(2, "gap-002", "employer_name", "missing_required", SOURCE_URL),
    ]
    assert len(gaps.records) == 6
    assert all(record.employer_name for record in gaps.records)


# Whole-document problems


@pytest.mark.parametrize("html", ["", " \n\t", b"", b"\n"])
def test_empty_document_is_an_error(html):
    with pytest.raises(HtmlStructureError, match="empty"):
        parse_employer_directory(html, SOURCE_URL)


def test_empty_fixture_is_an_error(load_html):
    with pytest.raises(HtmlStructureError, match="empty"):
        parse_employer_directory(load_html("empty.html"), SOURCE_URL)


@pytest.mark.parametrize("name", ["unexpected_structure.html", "redesigned_directory.html"])
def test_unexpected_structure_is_an_error(load_html, name):
    with pytest.raises(HtmlStructureError):
        parse_employer_directory(load_html(name), SOURCE_URL)


def test_explicit_no_results_page_is_a_valid_empty_result(load_html):
    result = parse_employer_directory(load_html("no_results.html"), SOURCE_URL)
    assert (result.records, result.issues) == ([], [])


# Malformed HTML


def test_malformed_card_never_borrows_values_from_the_next_employer(malformed):
    record = by_id(malformed, "bad-001")
    assert record.employer_name == "Zugspitz Compilers GmbH"
    assert record.website_url == "https://zugspitz.example/"
    assert record.location is None  # "Freising" belongs to bad-002.
    assert record.description is None


def test_cards_after_broken_markup_are_still_extracted(malformed):
    assert by_id(malformed, "bad-002").employer_name == "Karwendel Labs & Partner"
    assert by_id(malformed, "bad-002").location == "Freising"
    assert by_id(malformed, "bad-004").employer_name == "Eibsee Audio GmbH"


def test_malformed_fields_are_reported(malformed):
    assert [(i.source_record_id, i.field, i.reason) for i in malformed.issues] == [
        ("bad-001", "description", "ambiguous_structure"),
        ("bad-002", "website_url", "unusable_url"),
        ("bad-003", "employer_name", "ambiguous_structure"),
    ]


# Your B02 exercise. These are expected failures until parse_employer_table exists.
# Delete the marker below when you start, then make the four tests pass.

b02_exercise = pytest.mark.xfail(
    raises=NotImplementedError, reason="B02 exercise: parse_employer_table"
)


@b02_exercise
def test_exercise_complete_table_row(load_html):
    result = parse_employer_table(load_html("employer_table.html"), SOURCE_URL)
    assert result.records[1] == EmployerRecord(
        source_record_id="tab-002",
        employer_name="Alpenquant Analytics AG",
        description=None,
        location="Garching bei München",
        website_url="https://directory.example/companies/alpenquant",
        career_url=None,
        industry="Data & AI",
        source_url=SOURCE_URL,
    )


@b02_exercise
def test_exercise_missing_table_values(load_html):
    result = parse_employer_table(load_html("employer_table.html"), SOURCE_URL)
    assert [r.source_record_id for r in result.records] == ["tab-001", "tab-002", "tab-003"]
    assert result.records[2].location is None
    assert result.records[2].website_url is None
    assert result.issues == [
        ParseIssue(4, "tab-004", "employer_name", "missing_required", SOURCE_URL)
    ]


@b02_exercise
def test_exercise_columns_are_found_by_header():
    html = """<table class="employer-table">
    <thead><tr><th>Location</th><th>Name</th></tr></thead>
    <tbody><tr><td>Dachau</td><td>Eibsee Audio GmbH</td></tr></tbody></table>"""
    record = parse_employer_table(html, SOURCE_URL).records[0]
    assert (record.employer_name, record.location) == ("Eibsee Audio GmbH", "Dachau")
    assert (record.industry, record.website_url) == (None, None)


@b02_exercise
def test_exercise_page_without_the_table_is_an_error(load_html):
    with pytest.raises(HtmlStructureError):
        parse_employer_table(load_html("unexpected_structure.html"), SOURCE_URL)
