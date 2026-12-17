# Bank Branch & Workforce Dashboard

**Live dashboard:** https://your-app-name.streamlit.app

Where are Canada's biggest banks opening and closing branches, and how is their workforce spread across the provinces?

Banks in Canada with $1B+ in equity must publish a yearly Public Accountability Statement. It lists the branches they opened and closed in each province and how many full-time and part-time employees they have in each province. This project turns those PDF reports into a database and an interactive dashboard.

## What it shows (first version)

- Employees by province for RBC, TD and BMO, fiscal 2025 (years end October 31)
- Each bank's total workforce and its part-time share
- Which provinces each bank's workforce is concentrated in

## Coming next

- Branch openings and closures, extracted automatically from the PDFs and shown on a map
- All six big banks (adding Scotiabank, CIBC, National Bank)
- Fiscal 2023 to 2025, to show trends
- Automated tests running on every push (GitHub Actions)

## How it works

```
Bank PDF reports  ->  Python pipeline  ->  PostgreSQL (tables + SQL views)  ->  Streamlit dashboard
```

- `data/raw/` holds the source data, with the report and page each number came from
- `sql/` holds the database schema and the views the dashboard reads
- `src/` holds the loading and query code
- `app.py` is the dashboard

## Tech

Python, pandas, SQLAlchemy, PostgreSQL, Streamlit, pytest

## Run it locally

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL=postgresql+psycopg://localhost/bankdash
streamlit run app.py
```

## Data sources

- [RBC 2025 Public Accountability Statement](https://www.rbc.com/community-sustainability/_assets-custom/pdf/public-accountability-statement-2025.pdf)
- [TD 2025 Public Accountability Statement](https://www.td.com/content/dam/tdcom/canada/about-td/pdf/esg/2025-public-accountability-statement-en.pdf)
- BMO Sustainability Report and Public Accountability Statement (link added with the data)
- [Canadian Bankers Association, bank employment by province](https://cba.ca/Assets/CanadianBankersAssociation/Documents/Articles/Statistics/employmentstatistics2024en.pdf)
