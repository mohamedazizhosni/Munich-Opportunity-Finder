"""The Munich-area workplace list from docs/discovery/geography.md."""

from dataclasses import dataclass
import re
from typing import Literal

from .text import comparison_key


MUNICIPALITIES = (
    "München", "Garching bei München", "Unterföhring", "Ismaning", "Ottobrunn",
    "Taufkirchen (Landkreis München)", "Unterschleißheim", "Planegg", "Freising",
    "Hallbergmoos", "Aschheim", "Neubiberg", "Unterhaching", "Pullach im Isartal",
    "Gilching", "Weßling", "Germering", "Gräfelfing", "Haar",
    "Feldkirchen (Landkreis München)", "Oberschleißheim", "Gauting", "Dachau",
    "Karlsfeld", "Erding", "Fürstenfeldbruck", "Höhenkirchen-Siegertsbrunn", "Poing",
    "Vaterstetten", "Brunnthal", "Grasbrunn", "Putzbrunn", "Kirchheim bei München",
    "Eching (Landkreis Freising)", "Neufahrn bei Freising",
    "Holzkirchen (Landkreis Miesbach)",
)
_ALIASES = {
    "Munich": "München",
    "Munchen": "München",
    "Garching b. München": "Garching bei München",
    "Garching near Munich": "Garching bei München",
    "Pullach": "Pullach im Isartal",
    "Martinsried": "Planegg",
    "Parsdorf": "Vaterstetten",
    "Stockdorf": "Gauting",
    "Oberpfaffenhofen": "Weßling",
}
# These names also exist elsewhere, so without a district a person has to check.
_NEEDS_DISTRICT = (
    "garching", "taufkirchen", "eching", "feldkirchen", "kirchheim", "neufahrn", "holzkirchen",
)
_NEUTRAL_WORDS = {"germany", "deutschland", "de", "deu", "bavaria", "bayern", "by"}

_PLACES = sorted(
    [(comparison_key(name), name) for name in MUNICIPALITIES]
    + [(comparison_key(alias), name) for alias, name in _ALIASES.items()],
    key=lambda place: -len(place[0]),
)

AreaStatus = Literal["in_area", "review", "outside", "unknown"]


@dataclass(frozen=True)
class AreaMatch:
    status: AreaStatus
    municipalities: tuple[str, ...] = ()


def match_area(location: str | None) -> AreaMatch:
    """Classify a published location without guessing.

    Any extra word next to a known town, such as another city, "Remote" or
    "Greater", gives "review" because the actual workplace is not certain.
    """
    rest = comparison_key(location or "")
    if not rest:
        return AreaMatch("unknown")
    found: list[str] = []
    for key, municipality in _PLACES:  # Longest first: "Garching bei München" is not München.
        rest, count = re.subn(rf"\b{key}\b", " ", rest)
        if count and municipality not in found:
            found.append(municipality)
    extra = [w for w in rest.split() if w not in _NEUTRAL_WORDS and not w.isdigit()]
    if found:
        return AreaMatch("review" if extra else "in_area", tuple(found))
    if len(extra) == 1 and extra[0] in _NEEDS_DISTRICT:
        return AreaMatch("review")
    return AreaMatch("outside")
