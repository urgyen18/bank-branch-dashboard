from pathlib import Path

import pandas as pd
import pytest

from src.db import load_employees
from src.provinces import normalize_province

CSV = Path(__file__).parent.parent / "data" / "raw" / "employees_by_province.csv"


def test_normalize_handles_variants():
    assert normalize_province("Québec") == "Quebec"
    assert normalize_province("PEI") == "Prince Edward Island"
    assert normalize_province("  ontario ") == "Ontario"


def test_normalize_rejects_unknown():
    with pytest.raises(ValueError):
        normalize_province("Atlantis")


def test_load_puts_every_row_in(engine):
    assert load_employees(engine, CSV) == len(pd.read_csv(CSV))


def test_loading_twice_does_not_duplicate(engine):
    first = load_employees(engine, CSV)
    second = load_employees(engine, CSV)
    assert first == second