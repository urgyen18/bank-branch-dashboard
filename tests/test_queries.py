import pandas as pd
import pytest
from sqlalchemy import text

from src.queries import bank_totals, province_share

ROWS = [
    # bank, province, full_time, part_time, total
    ("RBC", "Ontario", 80, 20, 100),
    ("RBC", "Quebec", 20, 30, 50),
    ("TD", "Ontario", 90, 10, 100),
    ("TD", "Quebec", 0, 0, 0),
]


@pytest.fixture
def engine_small(engine):
    with engine.begin() as conn:
        for bank, province, ft, pt, total in ROWS:
            conn.execute(
                text("INSERT INTO employees_by_province (bank, fiscal_year, province, full_time, part_time, total) "
                     "VALUES (:bank, 2025, :province, :ft, :pt, :total)"),
                {"bank": bank, "province": province, "ft": ft, "pt": pt, "total": total},
            )
    return engine


def test_bank_totals_add_up(engine_small):
    totals = bank_totals(engine_small).set_index("bank")
    assert totals.loc["RBC", "total"] == 150
    assert totals.loc["TD", "total"] == 100


def test_part_time_share(engine_small):
    totals = bank_totals(engine_small).set_index("bank")
    assert totals.loc["RBC", "part_time_share"] == pytest.approx(50 / 150)


def test_province_shares_sum_to_one_per_bank(engine_small):
    shares = province_share(engine_small)
    sums = shares.groupby("bank")["share_of_bank_workforce"].sum()
    assert sums.round(6).eq(1).all()


def test_province_with_zero_employees_shows_zero(engine_small):
    shares = province_share(engine_small).set_index(["bank", "province"])
    assert shares.loc[("TD", "Quebec"), "total"] == 0
    assert shares.loc[("TD", "Quebec"), "share_of_bank_workforce"] == 0