"""Comparison keys for names and places. Never use these as display values."""

import re
import unicodedata


_GERMAN = str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"})


def comparison_key(value: str) -> str:
    """Lowercase, spell out umlauts, drop accents and turn punctuation into spaces."""
    composed = unicodedata.normalize("NFC", value).casefold().translate(_GERMAN)
    plain = "".join(
        c for c in unicodedata.normalize("NFKD", composed) if not unicodedata.combining(c)
    )
    return " ".join(re.findall(r"[a-z0-9]+", plain))
