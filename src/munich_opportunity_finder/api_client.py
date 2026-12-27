"""Polite JSON GET requests: spacing, timeouts, limited retries and clear errors.

This module knows nothing about companies or jobs. It never logs query strings,
because other APIs may carry credentials in them.
"""

from dataclasses import dataclass
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
import logging
import time
from typing import Any, Callable

import requests

from .config import Settings
from .structured_data import StructuredDataError


logger = logging.getLogger(__name__)

USER_AGENT = "munich-opportunity-finder/0.1"
TRANSIENT_STATUSES = frozenset({429, 500, 502, 503, 504})
MAX_WAIT_SECONDS = 30.0


class ApiError(Exception):
    """A request that did not produce a usable response."""


class ApiConnectionError(ApiError):
    """The server could not be reached or the connection broke."""


class ApiTimeoutError(ApiError):
    """The server did not answer in time."""


class ApiHttpError(ApiError):
    """The server answered with a status other than 2xx."""

    def __init__(self, status: int) -> None:
        super().__init__(f"HTTP {status}")
        self.status = status


@dataclass(frozen=True)
class ApiResponse:
    body: Any
    url: str
    status: int
    content_type: str
    acquired_at: str


class ApiClient:
    """One session per source, so spacing applies to every request sent to it."""

    def __init__(
        self,
        source_id: str,
        settings: Settings,
        *,
        session: requests.Session | None = None,
        sleep: Callable[[float], None] = time.sleep,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.source_id = source_id
        self._timeout = settings.http_timeout_seconds
        self._max_retries = settings.max_retries
        self._delay = settings.request_delay_seconds
        self._session = session or requests.Session()
        self._sleep = sleep
        self._clock = clock
        self._last_finished: float | None = None

    def get_json(self, url: str, params: dict[str, str | int] | None = None) -> ApiResponse:
        """Return a decoded 2xx response, or raise ApiError or StructuredDataError."""
        for attempt in range(self._max_retries + 1):
            wait: float | None = None
            try:
                response = self._send(url, params)
            except requests.exceptions.Timeout:
                error: ApiError = ApiTimeoutError("Request timed out")
                transient = True
            except requests.exceptions.SSLError:
                error, transient = ApiConnectionError("TLS verification failed"), False
            except (
                requests.exceptions.ConnectionError,
                requests.exceptions.ChunkedEncodingError,
            ):
                error, transient = ApiConnectionError("Connection failed"), True
            except requests.exceptions.RequestException as exc:
                # The class name is enough. The message can contain the full URL.
                error, transient = ApiConnectionError(type(exc).__name__), False
            else:
                logger.info(
                    "api_response source=%s status=%s attempt=%s bytes=%s",
                    self.source_id, response.status_code, attempt + 1, len(response.content),
                )
                if 200 <= response.status_code < 300:
                    return _decode(response)
                error = ApiHttpError(response.status_code)
                transient = response.status_code in TRANSIENT_STATUSES
                wait = parse_retry_after(response.headers.get("Retry-After"))

            if wait is None:
                wait = min(2.0**attempt, MAX_WAIT_SECONDS)
            # A server asking for a long pause means stop, not retry sooner.
            if not transient or attempt == self._max_retries or wait > MAX_WAIT_SECONDS:
                logger.warning(
                    "api_failure source=%s error=%s attempts=%s",
                    self.source_id, error, attempt + 1,
                )
                raise error
            logger.info("api_retry source=%s error=%s wait=%.1f", self.source_id, error, wait)
            self._sleep(wait)
        raise AssertionError("unreachable")

    def _send(self, url: str, params: dict[str, str | int] | None) -> requests.Response:
        if self._last_finished is not None:
            remaining = self._delay - (self._clock() - self._last_finished)
            if remaining > 0:
                self._sleep(remaining)
        try:
            return self._session.get(
                url,
                params=params,
                headers={"Accept": "application/json", "User-Agent": USER_AGENT},
                timeout=self._timeout,
                allow_redirects=False,
            )
        finally:
            self._last_finished = self._clock()


def parse_retry_after(value: str | None, now: datetime | None = None) -> float | None:
    """Read Retry-After as seconds or as an HTTP date. Unreadable values give None."""
    if value is None:
        return None
    value = value.strip()
    if value.isascii() and value.isdigit():
        return float(value)
    try:
        moment = parsedate_to_datetime(value)
    except ValueError:
        return None
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=UTC)
    return max(0.0, (moment - (now or datetime.now(UTC))).total_seconds())


def _decode(response: requests.Response) -> ApiResponse:
    try:
        body = response.json()
    except requests.exceptions.JSONDecodeError:
        raise StructuredDataError("Response is not valid JSON") from None
    return ApiResponse(
        body=body,
        url=response.url,
        status=response.status_code,
        content_type=response.headers.get("Content-Type", ""),
        acquired_at=datetime.now(UTC).isoformat(timespec="seconds"),
    )
