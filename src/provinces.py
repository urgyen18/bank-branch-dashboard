import unicodedata

CANONICAL = [
    "Newfoundland and Labrador", "Prince Edward Island", "Nova Scotia",
    "New Brunswick", "Quebec", "Ontario", "Manitoba", "Saskatchewan",
    "Alberta", "British Columbia", "Yukon", "Northwest Territories", "Nunavut",
]

ABBREVIATIONS = {
    "nl": "Newfoundland and Labrador", "pei": "Prince Edward Island",
    "pe": "Prince Edward Island", "ns": "Nova Scotia", "nb": "New Brunswick",
    "qc": "Quebec", "on": "Ontario", "mb": "Manitoba", "sk": "Saskatchewan",
    "ab": "Alberta", "bc": "British Columbia", "yt": "Yukon",
    "nt": "Northwest Territories", "nu": "Nunavut",
}


def _simplify(name: str) -> str:
    """Lowercase, trim spaces, and remove accents (Québec -> quebec)."""
    no_accents = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return no_accents.strip().lower()


LOOKUP = {_simplify(p): p for p in CANONICAL} | ABBREVIATIONS


def normalize_province(name: str) -> str:
    key = _simplify(name)
    if key not in LOOKUP:
        raise ValueError(f"Unknown province or territory: {name!r}")
    return LOOKUP[key]