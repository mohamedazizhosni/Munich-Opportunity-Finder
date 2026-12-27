"""Check a small employer sample against GLEIF. Sends real requests.

Run from the repository root: uv run --locked python scripts/verify_employers.py

Raw responses go to data/bronze/gleif/ and the summary to data/exports/. Both are
ignored by Git. GLEIF data is CC0, but raw pages can include sole traders' names.
"""

import csv
from datetime import UTC, datetime
import json

from munich_opportunity_finder.api_client import ApiClient, ApiError
from munich_opportunity_finder.config import PROJECT_ROOT, Settings
from munich_opportunity_finder.employer_verification import MatchDecision, decide_match
from munich_opportunity_finder.gleif import search_by_name
from munich_opportunity_finder.logging_config import configure_logging
from munich_opportunity_finder.structured_data import StructuredDataError


COUNTRY = "DE"


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def main() -> None:
    settings = Settings()
    configure_logging(settings.log_level)
    client = ApiClient("gleif", settings)
    seeds = {
        row["employer_id"]: row
        for row in read_csv(PROJECT_ROOT / "docs" / "discovery" / "employer_seeds.csv")
    }
    run = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    raw_path = settings.bronze_dir / "gleif" / f"{run}.jsonl"
    summary_path = settings.exports_dir / f"gleif_verification_{run}.csv"
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    with raw_path.open("x", encoding="utf-8", newline="\n") as raw:
        for item in read_csv(PROJECT_ROOT / "config" / "gleif_sample.csv"):
            entities, responses = [], []
            if item["not_applicable_reason"]:
                decision = MatchDecision("not_applicable", reason=item["not_applicable_reason"])
            else:
                try:
                    search = search_by_name(
                        client, settings.gleif_api_url, item["query"],
                        country=COUNTRY, max_pages=settings.max_pages,
                    )
                except (ApiError, StructuredDataError) as error:
                    decision = MatchDecision("request_failed", reason=str(error))
                    raw.write(json.dumps({
                        "source_id": "gleif", "employer_id": item["employer_id"],
                        "query": item["query"], "extraction_status": "failed",
                        "error": str(error),
                        "acquired_at": datetime.now(UTC).isoformat(timespec="seconds"),
                    }, ensure_ascii=False) + "\n")
                else:
                    entities, responses = search.entities, search.responses
                    decision = decide_match(
                        item["query"], item["query_basis"], entities, truncated=search.truncated
                    )
            for response in responses:
                raw.write(json.dumps({
                    "source_id": "gleif", "employer_id": item["employer_id"],
                    "query": item["query"], "source_url": response.url,
                    "http_status": response.status, "content_type": response.content_type,
                    "extraction_status": "parsed", "acquired_at": response.acquired_at,
                    "body": response.body,
                }, ensure_ascii=False) + "\n")

            entity = decision.entity
            office = entity.headquarters_address if entity else None
            rows.append({
                "employer_id": item["employer_id"],
                "candidate_name": seeds[item["employer_id"]]["employer_name"],
                "organization_type": item["organization_type"],
                "search_query": item["query"],
                "query_basis": item["query_basis"],
                "matching_entities": len(entities) if responses else None,
                "match_status": decision.status,
                "lei": entity.lei if entity else None,
                "legal_name": entity.legal_name if entity else None,
                "entity_status": entity.entity_status if entity else None,
                "registration_status": entity.registration_status if entity else None,
                "headquarters_city": office.city if office else None,
                "headquarters_country": office.country if office else None,
                "match_evidence": decision.evidence,
                "ambiguity_reason": decision.reason,
                "source_url": entity.source_url if entity else (responses[0].url if responses else None),
                "acquired_at": responses[0].acquired_at if responses else None,
            })

    with summary_path.open("x", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        detail = row["legal_name"] or row["ambiguity_reason"]
        print(f"{row['match_status']:15} {row['candidate_name']:28} {row['matching_entities']} | {detail}")
    print(f"\nRaw: {raw_path}\nSummary: {summary_path}")


if __name__ == "__main__":
    main()
