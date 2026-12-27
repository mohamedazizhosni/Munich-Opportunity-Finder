"""Read the fictional ATS job feed used for practice. Real feeds need their own mapping."""

from dataclasses import dataclass

from lxml import etree

from .structured_data import StructuredDataError, parse_xml


NAMESPACES = {"j": "https://ats.example/ns/jobs"}


@dataclass(frozen=True)
class FeedJob:
    job_id: str
    title: str
    employer: str | None
    locations: tuple[str, ...]
    employment_type: str | None
    published_on: str | None
    apply_url: str | None


def parse_job_feed(content: bytes) -> list[FeedJob]:
    root = parse_xml(content)
    if root.tag != f"{{{NAMESPACES['j']}}}jobs":
        raise StructuredDataError("Root element is not the expected jobs feed")
    return [_parse_job(job) for job in root.findall("j:job", NAMESPACES)]


def _parse_job(job: etree._Element) -> FeedJob:
    job_id, title = (job.get("id") or "").strip(), _text(job, "j:title")
    if not job_id or title is None:
        raise StructuredDataError("A job has no id or title")
    locations = [" ".join((node.text or "").split()) for node in job.findall("j:locations/j:location", NAMESPACES)]
    link = job.find("j:apply", NAMESPACES)
    return FeedJob(
        job_id=job_id,
        title=title,
        employer=_text(job, "j:employer/j:name"),
        locations=tuple(place for place in locations if place),
        employment_type=_text(job, "j:employmentType"),
        published_on=_text(job, "j:published"),
        apply_url=link.get("href") if link is not None else None,
    )


def _text(job: etree._Element, path: str) -> str | None:
    value = job.findtext(path, namespaces=NAMESPACES)
    return " ".join(value.split()) or None if value else None
