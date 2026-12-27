"""Show possible Munich internships from Arbeitnow. Sends real requests.

Run from the repository root: uv run --locked python scripts/preview_internships.py --pages 5

Results are printed and never saved, because Arbeitnow allows personal, temporary
viewing only. Listings come from https://www.arbeitnow.com. Check the employer's own
page before applying: a listing here is not proof that the position is still open.
"""

import argparse
from collections import Counter

from munich_opportunity_finder.api_client import ApiClient
from munich_opportunity_finder.config import Settings
from munich_opportunity_finder.geography import match_area
from munich_opportunity_finder.logging_config import configure_logging
from munich_opportunity_finder.pagination import collect_numbered_pages
from munich_opportunity_finder.vacancies import (
    ARBEITNOW_URL,
    classify_employment,
    is_target_role,
    parse_arbeitnow_page,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Preview Munich internships, without saving.")
    parser.add_argument("--pages", type=int, default=5, choices=range(1, 16), metavar="1-15")
    pages = parser.parse_args().pages
    settings = Settings()
    configure_logging(settings.log_level)
    client = ApiClient("arbeitnow", settings)

    result = collect_numbered_pages(
        lambda number: parse_arbeitnow_page(client.get_json(ARBEITNOW_URL, {"page": number})),
        pages,
    )
    # New jobs shift the pages while we read, so the same listing can appear twice.
    jobs = list({job.url: job for job in result.items}.values())
    kinds = Counter(classify_employment(job.title, job.job_types) for job in jobs)
    dates = [job.published_at[:10] for job in jobs]
    print(f"{len(jobs)} listings, {min(dates, default='-')} to {max(dates, default='-')}")
    print(f"Employment: {dict(kinds)}")

    shown = 0
    for job in sorted(jobs, key=lambda job: job.published_at, reverse=True):
        kind, area = classify_employment(job.title, job.job_types), match_area(job.location)
        if kind == "other" or area.status not in {"in_area", "review"}:
            continue
        shown += 1
        role = "target role" if is_target_role(job.title) else "other field"
        print(f"\n{job.title} | {job.company}\n  {job.location} ({area.status}) | {kind} | {role}"
              f" | listed {job.published_at[:10]} | status unknown\n  {job.url}")
    print(f"\n{shown} possible Munich-area internships. Source: https://www.arbeitnow.com")


if __name__ == "__main__":
    main()
