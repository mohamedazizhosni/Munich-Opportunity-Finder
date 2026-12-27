"""Read Arbeitnow job listings and pick out possible Munich internships.

Arbeitnow allows personal, temporary viewing only. Keep results in memory and do
not write them to data/ or commit them.
"""

from dataclasses import dataclass
from datetime import UTC, datetime
import re
from typing import Any, Literal

from .api_client import ApiResponse
from .pagination import Page
from .structured_data import StructuredDataError, optional_text, required_objects, required_text
from .text import comparison_key


ARBEITNOW_URL = "https://www.arbeitnow.com/api/job-board-api"

EmploymentType = Literal["internship", "ambiguous", "other"]

_INTERNSHIP = re.compile(r"\b(interns?|internships?|\w*praktikum|praktika|praktikant\w*|praxissemester)\b")
_SCHOOL = re.compile(r"\bschueler\w*")
_WORKING_STUDENT = re.compile(r"\b(werkstudent\w*|working students?)\b")
_TARGET_ROLE = re.compile(
    r"\b(\w*software\w*|\w*entwickl\w*|developer|development engineer|programm\w+|backend|back end"
    r"|frontend|front end|full ?stack|data (engineer\w*|scien\w*)|datenengineering|machine learning"
    r"|deep learning|ml|ai|ki|genai|llm|nlp|kuenstliche intelligenz|artificial intelligence"
    r"|computer vision|robot\w*|informatik|computer science)\b"
)


@dataclass(frozen=True)
class VacancyPreview:
    """The current status is always unknown until the employer's page is checked."""

    title: str
    company: str
    location: str | None
    remote: bool
    job_types: tuple[str, ...]
    published_at: str
    url: str


def parse_arbeitnow_page(response: ApiResponse) -> Page:
    records = required_objects(response.body, "data")
    links = response.body.get("links")
    if not isinstance(links, dict) or "next" not in links:
        raise StructuredDataError("links.next is missing")
    return Page([_parse_vacancy(r) for r in records], has_next=links["next"] is not None)


def _parse_vacancy(record: dict[str, Any]) -> VacancyPreview:
    created, job_types = record.get("created_at"), record.get("job_types") or []
    if type(created) is not int:
        raise StructuredDataError("created_at is not a Unix timestamp")
    if not isinstance(job_types, list) or not all(isinstance(t, str) for t in job_types):
        raise StructuredDataError("job_types is not a list of text")
    return VacancyPreview(
        title=required_text(record, "title"),
        company=required_text(record, "company_name"),
        location=optional_text(record, "location"),
        remote=record.get("remote") is True,
        job_types=tuple(job_types),
        published_at=datetime.fromtimestamp(created, UTC).isoformat(),
        url=required_text(record, "url"),
    )


def classify_employment(title: str, job_types: tuple[str, ...]) -> EmploymentType:
    """Trust the title first. A job-type label alone, or a mixed offer, needs a check."""
    key = comparison_key(title)
    if _SCHOOL.search(key):
        return "other"
    working_student = _WORKING_STUDENT.search(key) is not None
    if _INTERNSHIP.search(key):
        return "ambiguous" if working_student else "internship"
    if working_student:
        return "other"  # Boards often label these "Intern", but the title is clear.
    labels = comparison_key(" ".join(job_types))
    return "ambiguous" if _INTERNSHIP.search(labels) else "other"


def is_target_role(title: str) -> bool:
    """A broad keyword screen for software, data and AI roles. Not a match score."""
    return _TARGET_ROLE.search(comparison_key(title)) is not None
