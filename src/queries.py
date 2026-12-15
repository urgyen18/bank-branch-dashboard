import pandas as pd


def bank_totals(engine) -> pd.DataFrame:
    """One row per bank: full-time, part-time, total and part-time share."""
    return pd.read_sql("SELECT * FROM v_bank_totals ORDER BY total DESC", engine)


def province_share(engine) -> pd.DataFrame:
    """One row per bank and province: employees and share of that bank's workforce."""
    return pd.read_sql("SELECT * FROM v_province_share ORDER BY bank, total DESC", engine)