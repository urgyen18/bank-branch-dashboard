from pathlib import Path

import pandas as pd

CSV_PATH = Path(__file__).parent.parent / "data" / "raw" / "employees_by_province.csv"


def load():
    return pd.read_csv(CSV_PATH)


def test_header():
    assert list(load().columns) == [
        "bank", "fiscal_year", "province",
        "full_time", "part_time", "total",
        "source_url", "source_page",
    ]


def test_banks():
    assert set(load()["bank"]) == {"RBC", "TD", "BMO"}


def test_no_negative_numbers():
    df = load()
    assert (df[["full_time", "part_time", "total"]] >= 0).all().all()


def test_totals_add_up():
    df = load()
    bad = df[df["full_time"] + df["part_time"] != df["total"]]
    assert bad.empty, f"Rows where full_time + part_time != total:\n{bad}"


def test_one_row_per_bank_province_year():
    df = load()
    assert not df.duplicated(["bank", "fiscal_year", "province"]).any()