from src.db import create_schema, get_engine, load_employees

engine = get_engine()
create_schema(engine)
rows = load_employees(engine, "data/raw/employees_by_province.csv")
print(f"Loaded {rows} rows")