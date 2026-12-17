import streamlit as st

from src.db import get_engine
from src.queries import bank_totals, province_share

st.title("Canadian Bank Workforce Dashboard")
st.write("How are RBC, TD and BMO's Canadian employees spread across the provinces? (Fiscal 2025)")

def database_url():
    """Use Streamlit's Secrets when deployed; return None locally so .env is used."""
    try:
        return st.secrets["DATABASE_URL"]
    except Exception:
        return None


try:
    engine = get_engine(database_url())
    totals = bank_totals(engine)
    shares = province_share(engine)

except Exception:
    st.error("Couldn't load the data right now.")
    st.stop()

cols = st.columns(3)

for col, row in zip(cols, totals.itertuples()):
    col.metric(label=row.bank, value=f"{row.total:,}")

st.subheader("Employees by province")

exclude_ontario = st.checkbox("Exclude Ontario (it's much larger than other provinces)")

by_province = shares.pivot(index="province", columns="bank", values="total").fillna(0)

if exclude_ontario:
    by_province = by_province.drop("Ontario")

st.bar_chart(by_province)

st.subheader("Findings")
st.markdown("""
- TD and RBC each have about 73,000 Canadian employees, about twice BMO's 36,000.
- TD's part-time share (9.7%) is about double RBC's (4.8%), but TD counts casual workers as part-time.
- BMO is the most Quebec-weighted (13.8% of its workforce), though RBC has the most Quebec employees.
""")

st.subheader("Sources")
st.markdown("""
- [RBC 2025 Public Accountability Statement](https://www.rbc.com/community-sustainability/_assets-custom/pdf/public-accountability-statement-2025.pdf), p. 23
- [TD 2025 Public Accountability Statement](https://www.td.com/content/dam/tdcom/canada/about-td/pdf/esg/2025-public-accountability-statement-en.pdf), p. 7
- [BMO 2025 Sustainability and Climate Report](https://www.bmo.com/dist/pdf/personal/about-bmo/sustainability_and_climate_report_interactive.pdf), p. 93

Headcounts as of October 31, 2025. Banks define part-time differently; cross-bank comparisons are approximate.
""")