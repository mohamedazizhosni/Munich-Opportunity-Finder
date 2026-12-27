"""HTTP behavior with fake sessions. No request leaves the computer."""

from datetime import UTC, datetime
import json
import logging

import pytest
import requests

from munich_opportunity_finder.api_client import (
    USER_AGENT,
    ApiClient,
    ApiConnectionError,
    ApiHttpError,
    ApiTimeoutError,
    parse_retry_after,
)
from munich_opportunity_finder.config import Settings
from munich_opportunity_finder.structured_data import StructuredDataError


URL = "https://api.example/items"


def reply(status=200, body=None, headers=None, raw=None):
    response = requests.Response()
    response.status_code = status
    response._content = raw if raw is not None else json.dumps(body or {}).encode()
    response.headers.update({"Content-Type": "application/json", **(headers or {})})
    response.url = URL
    return response


class FakeSession:
    """Returns or raises the given outcomes in order and records every call."""

    def __init__(self, *outcomes):
        self.outcomes = list(outcomes)
        self.calls = []

    def get(self, url, **kwargs):
        self.calls.append((url, kwargs))
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome


def make_client(*outcomes, clock=lambda: 0.0, **settings):
    session, sleeps = FakeSession(*outcomes), []
    options = {"request_delay_seconds": 0, "max_retries": 2, **settings}
    client = ApiClient(
        "demo", Settings(**options), session=session, sleep=sleeps.append, clock=clock
    )
    return client, session, sleeps


def test_success_returns_body_and_provenance():
    client, session, _ = make_client(reply(body={"ok": True}), http_timeout_seconds=7)
    response = client.get_json(URL, {"page": 1})
    assert (response.body, response.status, response.url) == ({"ok": True}, 200, URL)
    assert response.content_type == "application/json"
    assert datetime.fromisoformat(response.acquired_at).tzinfo is not None
    url, options = session.calls[0]
    assert (url, options["params"], options["timeout"]) == (URL, {"page": 1}, 7)
    assert options["headers"]["User-Agent"] == USER_AGENT
    assert options["allow_redirects"] is False


@pytest.mark.parametrize("status", [302, 400, 401, 403, 404])
def test_permanent_status_is_not_retried(status):
    client, session, sleeps = make_client(reply(status))
    with pytest.raises(ApiHttpError) as error:
        client.get_json(URL)
    assert error.value.status == status
    assert (len(session.calls), sleeps) == (1, [])


@pytest.mark.parametrize("status", [429, 500, 503])
def test_transient_status_is_retried_then_reported(status):
    client, session, sleeps = make_client(reply(status), reply(status), reply(status))
    with pytest.raises(ApiHttpError) as error:
        client.get_json(URL)
    assert error.value.status == status
    assert (len(session.calls), sleeps) == (3, [1.0, 2.0])


@pytest.mark.parametrize(
    ("failure", "expected"),
    [
        (requests.exceptions.ConnectionError("x"), ApiConnectionError),
        (requests.exceptions.ReadTimeout("x"), ApiTimeoutError),
        (requests.exceptions.ConnectTimeout("x"), ApiTimeoutError),
    ],
)
def test_network_failures_are_classified_and_retried(failure, expected):
    client, session, _ = make_client(failure, failure, failure)
    with pytest.raises(expected):
        client.get_json(URL)
    assert len(session.calls) == 3


def test_a_retry_can_succeed():
    client, _, _ = make_client(requests.exceptions.ReadTimeout(), reply(body={"ok": 1}))
    assert client.get_json(URL).body == {"ok": 1}


def test_tls_failure_and_disabled_retries_stop_immediately():
    client, session, _ = make_client(requests.exceptions.SSLError("x"))
    with pytest.raises(ApiConnectionError):
        client.get_json(URL)
    assert len(session.calls) == 1
    client, session, _ = make_client(reply(503), max_retries=0)
    with pytest.raises(ApiHttpError):
        client.get_json(URL)
    assert len(session.calls) == 1


def test_retry_after_is_respected():
    client, _, sleeps = make_client(reply(429, headers={"Retry-After": "7"}), reply())
    client.get_json(URL)
    assert sleeps == [7.0]


def test_long_retry_after_stops_instead_of_retrying_early():
    client, session, sleeps = make_client(reply(429, headers={"Retry-After": "3600"}))
    with pytest.raises(ApiHttpError):
        client.get_json(URL)
    assert (len(session.calls), sleeps) == (1, [])


@pytest.mark.parametrize(
    ("value", "seconds"),
    [
        (None, None), ("12", 12.0), ("soon", None), ("-5", None),
        ("Sun, 27 Dec 2026 12:00:30 GMT", 30.0),
        ("Sun, 27 Dec 2026 11:00:00 GMT", 0.0),
    ],
)
def test_parse_retry_after(value, seconds):
    assert parse_retry_after(value, datetime(2026, 12, 27, 12, tzinfo=UTC)) == seconds


def test_requests_are_spaced():
    times = iter([10.0, 10.25, 11.0])
    client, _, sleeps = make_client(
        reply(), reply(), clock=lambda: next(times), request_delay_seconds=1
    )
    client.get_json(URL)
    client.get_json(URL)
    assert sleeps == [0.75]


def test_invalid_json_is_a_data_error_and_not_retried():
    client, session, _ = make_client(reply(raw=b"<html>Login</html>"))
    with pytest.raises(StructuredDataError, match="JSON"):
        client.get_json(URL)
    assert len(session.calls) == 1


def test_logs_never_contain_query_values(caplog):
    caplog.set_level(logging.DEBUG)
    failure = requests.exceptions.InvalidURL("https://api.example/?key=secret-value")
    client, _, _ = make_client(reply(500), reply(), failure)
    client.get_json(URL, {"key": "secret-value"})
    with pytest.raises(ApiConnectionError) as error:
        client.get_json(URL, {"key": "secret-value"})
    assert "source=demo status=500 attempt=1" in caplog.text
    assert "secret-value" not in caplog.text + str(error.value)
