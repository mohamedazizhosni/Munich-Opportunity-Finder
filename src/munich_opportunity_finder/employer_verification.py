"""Decide whether a GLEIF search identifies an employer candidate. No requests here."""

from dataclasses import dataclass
from typing import Literal

from .geography import match_area
from .gleif import LegalEntity
from .text import comparison_key


MatchStatus = Literal["matched", "ambiguous", "no_match", "request_failed", "not_applicable"]
QueryBasis = Literal["seed_name", "known_legal_name"]

_LEGAL_FORM_WORDS = {
    "gmbh", "mbh", "ag", "aktiengesellschaft", "se", "kg", "kgaa", "ohg", "ug", "co",
    "kommanditgesellschaft", "haftungsbeschraenkt", "e", "v", "ev", "inc", "ltd",
}


@dataclass(frozen=True)
class MatchDecision:
    status: MatchStatus
    entity: LegalEntity | None = None
    evidence: str | None = None
    reason: str | None = None


def name_without_legal_form(name: str) -> str:
    """'Rohde & Schwarz GmbH & Co. KG' becomes 'rohde schwarz'."""
    words = comparison_key(name).split()
    while len(words) > 1 and words[-1] in _LEGAL_FORM_WORDS:
        words.pop()
    return " ".join(words)


def decide_match(
    query: str, basis: QueryBasis, entities: list[LegalEntity], *, truncated: bool
) -> MatchDecision:
    """Accept only one active entity with the same name and a second piece of evidence.

    A brand name needs a Munich-area headquarters as well. A full legal name must be
    identical, including its legal form. Everything else is left for a person.
    """
    if not entities:
        return MatchDecision("no_match", reason="GLEIF returned no entity for this query")
    if truncated:
        return MatchDecision("ambiguous", reason="Too many results to prove a unique match")

    key = comparison_key if basis == "known_legal_name" else name_without_legal_form
    same_name = [entity for entity in entities if key(entity.legal_name) == key(query)]
    active = [entity for entity in same_name if entity.entity_status == "ACTIVE"]
    if not same_name:
        return MatchDecision("ambiguous", reason="Only similar names were found")
    if not active:
        return MatchDecision("ambiguous", reason="The same name exists but is not active")
    if len(active) > 1:
        return MatchDecision("ambiguous", reason=f"{len(active)} active entities share this name")

    entity = active[0]
    if basis == "known_legal_name":
        return MatchDecision("matched", entity, "Unique active entity with the full legal name")
    city = entity.headquarters_address.city if entity.headquarters_address else None
    if match_area(city).status == "in_area":
        return MatchDecision("matched", entity, f"Unique active name, headquarters in {city}")
    return MatchDecision(
        "ambiguous", reason=f"Same name, but headquarters ({city or 'unknown'}) is not in the area"
    )
