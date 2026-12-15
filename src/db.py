import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

from src.provinces import normalize_province

SQL_DIR = Path(__file__).parent.parent / "sql"


def get_engine(url: str | None = None):
    """Connect to the database. Uses DATABASE_URL from .env if no url is given."""
    if url is None:
        load_dotenv()
        url = os.environ["DATABASE_URL"]
    return create_engine(url)


def create_schema(engine) -> None:
    """Create the tables and views (safe to run more than once)."""
    for filename in ["schema.sql", "views.sql"]:
        sql = (SQL_DIR / filename).read_text()
        with engine.begin() as conn:
            for statement in sql.split(";"):
                if statement.strip():
                    conn.execute(text(statement))

def load_employees(engine, csv_path) -> int:
    """Load the CSV into employees_by_province. Returns the table's row count."""
    df = pd.read_csv(csv_path)
    df["province"] = df["province"].map(normalize_province)

    with engine.begin() as conn:
        for bank, year in df[["bank", "fiscal_year"]].drop_duplicates().itertuples(index=False):
            conn.execute(
                text("DELETE FROM employees_by_province WHERE bank = :bank AND fiscal_year = :year"),
                {"bank": bank, "year": int(year)},
            )
        df.to_sql("employees_by_province", conn, if_exists="append", index=False)
        return conn.execute(text("SELECT COUNT(*) FROM employees_by_province")).scalar_one()