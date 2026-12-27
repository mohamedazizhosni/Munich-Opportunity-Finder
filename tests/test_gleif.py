from copy import deepcopy
from dataclasses import replace
import json
from pathlib import Path

import pytest

from munich_opportunity_finder.api_client import ApiHttpError, ApiResponse
from munich_opportunity_finder.employer_verification import decide_match, name_without_legal_form
from munich_opportunity_finder.gleif import get_by_lei, parse_page, search_by_name
from munich_opportunity_finder.structured_data import StructuredDataError


BASE = "https://api.gleif.org/api/v1"
FIXTURE = Path(__file__).parent / "fixtures" / "api" / "gleif_celonis_page1.json"
CELONIS_SE = "529900DCE9HLEPY8MW24"


class FakeClient:
    """Stands in for ApiClient. Answers with bodies, or raises, in order."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.calls = []

    def get_json(self, url, params=None):
        self.calls.append((url, params))
        answer = self.answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return respond(answer)


def respond(body):
    return ApiResponse(body, f"{BASE}/lei-records", 200, "application/vnd.api+json", "2026-12-27T00:00:00+00:00")


@pytest.fixture
def body():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


@pytest.fixture
def celonis(body):
    return next(e for e in parse_page(respond(body), 1).items if e.lei == CELONIS_SE)


def on_page(body, current, last, records=None):
    page = deepcopy(body)
    page["meta"]["pagination"].update(currentPage=current, lastPage=last)
    page["data"] = body["data"] if records is None else records
    return page


# Requests and pagination


def test_name_search_builds_the_documented_query(body):
    client = FakeClient(on_page(body, 1, 1))
    search_by_name(client, BASE, " Celonis,  SE ", country="DE", max_pages=5)
    assert client.calls == [(
        f"{BASE}/lei-records",
        {
            "filter[entity.legalName]": "Celonis SE",
            "filter[entity.legalAddress.country]": "DE",
            "page[size]": 100,
            "page[number]": 1,
        },
    )]


def test_name_search_follows_pages_and_keeps_raw_responses(body):
    client = FakeClient(on_page(body, 1, 2, body["data"][:3]), on_page(body, 2, 2, body["data"][3:]))
    result = search_by_name(client, BASE, "Celonis", country=None, max_pages=5)
    assert (len(result.entities), len(result.responses), result.truncated) == (5, 2, False)
    assert [params["page[number]"] for _, params in client.calls] == [1, 2]
    assert "filter[entity.legalAddress.country]" not in client.calls[0][1]


def test_name_search_reports_truncation(body):
    result = search_by_name(FakeClient(body), BASE, "Celonis", country=None, max_pages=1)
    assert result.truncated is True


def test_empty_result_and_blank_name(body):
    result = search_by_name(FakeClient(on_page(body, 1, 1, [])), BASE, "x", country=None, max_pages=1)
    assert (result.entities, result.truncated) == ([], False)
    with pytest.raises(ValueError):
        search_by_name(FakeClient(), BASE, " , ", country=None, max_pages=1)


def test_lookup_by_lei(body):
    record = next(r for r in body["data"] if r["id"] == CELONIS_SE)
    client = FakeClient({"data": record})
    entity = get_by_lei(client, BASE, CELONIS_SE.lower())
    assert entity.legal_name == "Celonis SE"
    assert client.calls == [(f"{BASE}/lei-records/{CELONIS_SE}", None)]


def test_lookup_distinguishes_unknown_lei_from_failure():
    assert get_by_lei(FakeClient(ApiHttpError(404)), BASE, CELONIS_SE) is None
    with pytest.raises(ApiHttpError):
        get_by_lei(FakeClient(ApiHttpError(503)), BASE, CELONIS_SE)
    for bad in ("", "../fields", "123"):
        with pytest.raises(ValueError):
            get_by_lei(FakeClient(), BASE, bad)


# Extraction


def test_real_response_is_extracted(celonis):
    assert celonis.legal_name == "Celonis SE"
    assert (celonis.entity_status, celonis.jurisdiction) == ("ACTIVE", "DE")
    assert celonis.headquarters_address.city == "München"
    assert celonis.headquarters_address.country == "DE"
    assert celonis.legal_address.city == "München"
    assert celonis.registration_status
    assert celonis.registration_authority_id.startswith("RA")
    assert celonis.source_url == f"{BASE}/lei-records/{CELONIS_SE}"
    assert celonis.acquired_at == "2026-12-27T00:00:00+00:00"


def test_missing_optional_fields_stay_unknown(body):
    record = body["data"][0]
    record["attributes"]["entity"] = {"legalName": {"name": "Demo"}, "headquartersAddress": None}
    record["attributes"]["registration"] = None
    del record["links"]
    entity = parse_page(respond(body), 1).items[0]
    assert entity.legal_name == "Demo"
    assert entity.headquarters_address is entity.legal_address is None
    assert entity.entity_status is entity.registration_status is entity.jurisdiction is None
    assert entity.registration_authority_id is None
    assert entity.source_url == f"{BASE}/lei-records"


@pytest.mark.parametrize(
    "change",
    [
        lambda b: b.pop("data"),
        lambda b: b.pop("meta"),
        lambda b: b["meta"]["pagination"].update(lastPage="2"),
        lambda b: b["meta"]["pagination"].update(currentPage=4),
        lambda b: b["data"][0]["attributes"].pop("entity"),
        lambda b: b["data"][0]["attributes"].update(lei=None),
        lambda b: b["data"][0]["attributes"]["entity"].update(legalName="text"),
        lambda b: b["data"][0]["attributes"]["entity"]["legalAddress"].update(addressLines="x"),
    ],
)
def test_unexpected_schema_is_an_error(body, change):
    change(body)
    with pytest.raises(StructuredDataError):
        parse_page(respond(body), 1)


# Match decisions


def in_city(entity, city):
    return replace(entity, headquarters_address=replace(entity.headquarters_address, city=city))


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("Rohde & Schwarz GmbH & Co. KG", "rohde schwarz"),
        ("Quantum-Systems GmbH", "quantum systems"),
        ("Müller e.V.", "mueller"),
        ("SE", "se"),
    ],
)
def test_legal_form_is_removed_for_comparison(name, expected):
    assert name_without_legal_form(name) == expected


def test_unique_name_with_local_headquarters_matches(celonis):
    decision = decide_match("Celonis", "seed_name", [celonis], truncated=False)
    assert (decision.status, decision.entity) == ("matched", celonis)


@pytest.mark.parametrize(
    ("change", "truncated", "reason"),
    [
        (lambda e: [e, replace(e, lei="X")], False, "2 active entities"),
        (lambda e: [in_city(e, "Berlin")], False, "not in the area"),
        (lambda e: [in_city(e, "Garching")], False, "not in the area"),
        (lambda e: [replace(e, headquarters_address=None)], False, "unknown"),
        (lambda e: [replace(e, entity_status="INACTIVE")], False, "not active"),
        (lambda e: [replace(e, entity_status=None)], False, "not active"),
        (lambda e: [replace(e, legal_name="Celonis Holding SE")], False, "similar"),
        (lambda e: [e], True, "Too many"),
    ],
)
def test_uncertain_results_are_not_matched(celonis, change, truncated, reason):
    decision = decide_match("Celonis", "seed_name", change(celonis), truncated=truncated)
    assert (decision.status, decision.entity) == ("ambiguous", None)
    assert reason in decision.reason


def test_full_legal_name_must_include_the_same_legal_form(celonis):
    elsewhere = in_city(celonis, "Berlin")
    assert decide_match("Celonis SE", "known_legal_name", [elsewhere], truncated=False).status == "matched"
    assert decide_match("Celonis AG", "known_legal_name", [elsewhere], truncated=False).status == "ambiguous"


def test_no_results_is_no_match():
    assert decide_match("Celonis", "seed_name", [], truncated=False).status == "no_match"
