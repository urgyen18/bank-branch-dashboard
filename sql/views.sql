DROP VIEW IF EXISTS v_bank_totals;
CREATE VIEW v_bank_totals AS
SELECT
    bank,
    fiscal_year,
    SUM(full_time) AS full_time,
    SUM(part_time) AS part_time,
    SUM(total)     AS total,
    1.0 * SUM(part_time) / SUM(total) AS part_time_share
FROM employees_by_province
GROUP BY bank, fiscal_year;

DROP VIEW IF EXISTS v_province_share;
CREATE VIEW v_province_share AS
SELECT
    bank,
    fiscal_year,
    province,
    total,
    1.0 * total / SUM(total) OVER (PARTITION BY bank, fiscal_year) AS share_of_bank_workforce
FROM employees_by_province;