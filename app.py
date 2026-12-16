import streamlit as st

from src.db import get_engine
from src.queries import bank_totals, province_share

st.title("Canadian Bank Workforce Dashboard")
st.write("How are RBC, TD and BMO's Canadian employees spread across the provinces? (Fiscal 2025)")

try:
    engine = get_engine()
    totals = bank_totals(engine)
    shares = province_share(engine)

except Exception:
    st.error("Couldn't load the data right now.")
    st.stop()

cols = st.columns(3)

for col, row in zip(cols, totals.itertuples()):
    col.metric(label=row.bank, value=f"{row.total:,}")

st.subheader("Employees by province")

by_province = shares.pivot(index="province", columns="bank", values="total").fillna(0)

st.bar_chart(by_province)

