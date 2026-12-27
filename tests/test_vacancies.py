import json
from pathlib import Path

import pytest

from munich_opportunity_finder.api_client import ApiResponse
from munich_opportunity_finder.geography import MUNICIPALITIES, match_area
from munich_opportunity_finder.structured_data import StructuredDataError
from munich_opportunity_finder.vacancies import (
    classify_employment,
    is_target_role,
    parse_arbeitnow_page,
)


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "api" / "job_board_page.json"


@pytest.fixture
def body():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def parse(body):
    return parse_arbeitnow_page(ApiResponse(body, "https://jobs.example/api", 200, "", ""))


def test_listing_fields_and_next_link(body):
    page = parse(body)
    job = page.items[0]
    assert (job.title, job.company) == ("Praktikum Softwareentwicklung (m/w/d)", "Isarlicht Robotics GmbH")
    assert (job.location, job.remote, job.job_types) == ("München", False, ("internship",))
    assert job.published_at.startswith("2026-12-26T")
    assert page.has_next is True
    body["links"]["next"] = None
    assert parse(body).has_next is False


@pytest.mark.parametrize(
    "change",
    [
        lambda b: b.pop("links"),
        lambda b: b.update(data=None),
        lambda b: b["data"][0].update(title=None),
        lambda b: b["data"][0].update(created_at="today"),
        lambda b: b["data"][0].update(job_types="internship"),
    ],
)
def test_changed_job_schema_is_an_error(body, change):
    change(body)
    with pytest.raises(StructuredDataError):
        parse(body)


@pytest.mark.parametrize(
    ("title", "labels", "expected"),
    [
        ("Machine Learning Intern", (), "internship"),
        ("Pflichtpraktikum Informatik", (), "internship"),
        ("Praktikant*in Software Engineering", (), "internship"),
        ("Praxissemester Softwareentwicklung", (), "internship"),
        ("Praktikum / Werkstudent (m/w/d) KI", (), "ambiguous"),
        ("Software Engineer", ("Intern",), "ambiguous"),
        ("Working Student Robotics", ("Intern",), "other"),
        ("Schülerpraktikum IT", ("internship",), "other"),
        ("Internal Auditor", (), "other"),
        ("International Sales Manager", ("Full Time",), "other"),
    ],
)
def test_employment_type(title, labels, expected):
    assert classify_employment(title, labels) == expected


@pytest.mark.parametrize(
    ("title", "expected"),
    [
        ("Praktikum Softwareentwicklung", True), ("Generative AI Intern", True),
        ("Praktikum Künstliche Intelligenz", True), ("Robotics Software Intern", True),
        ("Data Engineering Intern", True), ("Praktikum Datenengineering", True),
        ("Computer Vision Intern", True), ("Marketing Intern", False),
        ("Business Development Intern", False), ("Email Campaign Intern", False),
    ],
)
def test_role_screen(title, expected):
    assert is_target_role(title) is expected


def test_code_and_documentation_list_the_same_municipalities():
    text = (ROOT / "docs" / "discovery" / "geography.md").read_text(encoding="utf-8")
    nearby = text.split("nearby:\n")[1].split("outside_list:")[0]
    documented = {line.strip()[2:] for line in nearby.splitlines() if line.strip()}
    assert set(MUNICIPALITIES) == documented | {"München"}


@pytest.mark.parametrize(
    ("location", "status", "towns"),
    [
        ("Munich", "in_area", ("München",)),
        ("80331 Muenchen, Bayern, Germany", "in_area", ("München",)),
        ("Garching bei München", "in_area", ("Garching bei München",)),
        ("Martinsried", "in_area", ("Planegg",)),
        ("Garching", "review", ()),
        ("Garching an der Alz", "outside", ()),
        ("Berlin; Munich", "review", ("München",)),
        ("Remote - Munich", "review", ("München",)),
        ("Greater Munich", "review", ("München",)),
        ("Mönchengladbach", "outside", ()),
        ("Berlin", "outside", ()),
        (None, "unknown", ()),
        (" ", "unknown", ()),
    ],
)
def test_area(location, status, towns):
    match = match_area(location)
    assert (match.status, match.municipalities) == (status, towns)
