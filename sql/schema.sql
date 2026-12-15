CREATE TABLE IF NOT EXISTS employees_by_province (
    bank        TEXT    NOT NULL,
    fiscal_year INTEGER NOT NULL,
    province    TEXT    NOT NULL,
    full_time   INTEGER NOT NULL,
    part_time   INTEGER NOT NULL,
    total       INTEGER NOT NULL,
    source_url  TEXT,
    source_page INTEGER,
    PRIMARY KEY (bank, fiscal_year, province)
);