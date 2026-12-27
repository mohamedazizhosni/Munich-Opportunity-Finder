from pathlib import Path

import pytest

from munich_opportunity_finder.pagination import (
    Page,
    collect_numbered_pages,
    collect_offset_pages,
)
from munich_opportunity_finder.structured_data import (
    StructuredDataError,
    optional_object,
    optional_text,
    parse_xml,
    required_objects,
    required_text,
)
from munich_opportunity_finder.xml_feed import FeedJob, parse_job_feed


FEED = Path(__file__).parent / "fixtures" / "api" / "ats_feed.xml"


# JSON helpers


def test_nested_values_and_gaps():
    data = {"a": {"b": {"c": " München "}, "gone": None}, "blank": " "}
    assert optional_text(data, "a", "b", "c") == "München"
    assert optional_text(data, "a", "gone", "c") is None
    assert optional_text(data, "x", "y") is None
    assert optional_text(data, "blank") is None
    assert optional_object(data, "a", "b") == {"c": " München "}


def test_wrong_types_are_errors_not_missing_values():
    with pytest.raises(StructuredDataError, match="a is not an object"):
        optional_text({"a": []}, "a", "b")
    with pytest.raises(StructuredDataError, match="a is not text"):
        optional_text({"a": 5}, "a")
    with pytest.raises(StructuredDataError, match="a is missing"):
        required_text({}, "a")


def test_record_lists():
    assert required_objects({"data": []}, "data") == []
    for bad in ({}, [], {"data": None}, {"data": {}}, {"data": ["text"]}):
        with pytest.raises(StructuredDataError):
            required_objects(bad, "data")


# Pagination


def test_pagination_stops_at_the_last_page():
    pages = {1: Page([1, 2], True), 2: Page([3], False)}
    result = collect_numbered_pages(pages.__getitem__, max_pages=9)
    assert (result.items, result.pages_read, result.truncated) == ([1, 2, 3], 2, False)


def test_pagination_reports_when_the_limit_cut_it_short():
    result = collect_numbered_pages(lambda n: Page([n], True), max_pages=3)
    assert (result.items, result.pages_read, result.truncated) == ([1, 2, 3], 3, True)


def test_repeated_page_is_an_error():
    with pytest.raises(StructuredDataError, match="Page 2 repeats"):
        collect_numbered_pages(lambda n: Page(["same"], True), max_pages=5)


def test_empty_result_is_valid_and_limit_must_be_positive():
    assert collect_numbered_pages(lambda n: Page([], False), 1).items == []
    with pytest.raises(ValueError):
        collect_numbered_pages(lambda n: Page([], False), 0)


# XML


def test_feed_with_namespaces_and_missing_values():
    assert parse_job_feed(FEED.read_bytes()) == [
        FeedJob(
            "1001", "Praktikum Softwareentwicklung (m/w/d)", "Isarlicht Robotics GmbH",
            ("München", "Garching bei München"), "internship", "2026-12-01",
            "https://jobs.example/1001/apply",
        ),
        FeedJob("1002", "Machine Learning Intern", "Alpenquant Analytics AG", (), None, None, None),
    ]


def test_namespace_prefix_does_not_matter():
    xml = b'<x:jobs xmlns:x="https://ats.example/ns/jobs"><x:job id="1"><x:title>A</x:title></x:job></x:jobs>'
    assert parse_job_feed(xml)[0].title == "A"


@pytest.mark.parametrize("xml", [b"", b"<jobs>", b"<jobs><job></jobs>", b"not xml"])
def test_malformed_xml(xml):
    with pytest.raises(StructuredDataError, match="Malformed XML"):
        parse_xml(xml)


@pytest.mark.parametrize(
    "xml",
    [
        b"<jobs/>",
        b'<jobs xmlns="https://other.example/"/>',
        b'<jobs xmlns="https://ats.example/ns/jobs"><job id="1"/></jobs>',
        b'<jobs xmlns="https://ats.example/ns/jobs"><job><title>A</title></job></jobs>',
    ],
)
def test_unexpected_feed_structure(xml):
    with pytest.raises(StructuredDataError):
        parse_job_feed(xml)


def test_xml_entities_cannot_read_local_files(tmp_path):
    secret = tmp_path / "secret.txt"
    secret.write_text("private", encoding="utf-8")
    xml = f'<!DOCTYPE a [<!ENTITY x SYSTEM "{secret.as_uri()}">]><a>&x;</a>'
    assert "private" not in "".join(parse_xml(xml.encode()).itertext())


# Your B03.1 exercise. Delete the marker when you start.

b03_exercise = pytest.mark.xfail(
    raises=NotImplementedError, reason="B03.1 exercise: collect_offset_pages"
)


def offset_api(total, calls):
    def fetch(offset, limit):
        calls.append((offset, limit))
        return list(range(total))[offset : offset + limit]

    return fetch


@b03_exercise
def test_exercise_short_page_ends_the_list():
    calls = []
    result = collect_offset_pages(offset_api(5, calls), limit=2, max_pages=9)
    assert (result.items, result.truncated) == ([0, 1, 2, 3, 4], False)
    assert calls == [(0, 2), (2, 2), (4, 2)]


@b03_exercise
def test_exercise_exact_multiple_needs_one_empty_page():
    calls = []
    result = collect_offset_pages(offset_api(4, calls), limit=2, max_pages=9)
    assert (result.items, result.pages_read, result.truncated) == ([0, 1, 2, 3], 3, False)


@b03_exercise
def test_exercise_limit_is_reported():
    result = collect_offset_pages(offset_api(100, []), limit=10, max_pages=2)
    assert (len(result.items), result.pages_read, result.truncated) == (20, 2, True)


@b03_exercise
def test_exercise_repeated_page_is_an_error():
    with pytest.raises(StructuredDataError):
        collect_offset_pages(lambda offset, limit: ["same"] * limit, limit=2, max_pages=5)
