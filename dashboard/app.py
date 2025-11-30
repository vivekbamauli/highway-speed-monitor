import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
from datetime import datetime, timedelta

st.set_page_config(page_title="Highway Speed Monitor", layout="wide")

DB_PATH = Path(".env").read_text() if False else "traffic.db"  # simple
def get_conn():
    return sqlite3.connect(DB_PATH)

st.title("🚗 Highway Speed Monitoring Dashboard")

# KPIs
conn = get_conn()
viols = pd.read_sql_query("SELECT * FROM violations ORDER BY issue_ts DESC", conn)
cars = pd.read_sql_query("SELECT * FROM cars", conn)
conn.close()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Cars", len(cars))
col2.metric("Total Events", len(viols))
col3.metric("Warnings", (viols['type']=="Warning").sum() if not viols.empty else 0)
col4.metric("Challans", (viols['type']=="Challan").sum() if not viols.empty else 0)

st.subheader("Recent Violations")
if viols.empty:
    st.info("No violations yet. Start the processor.")
else:
    st.dataframe(viols, use_container_width=True)

st.subheader("Search by Car Number")
q = st.text_input("Car Number (exact or partial)")
if q:
    mask = viols['car_number'].str.contains(q, case=False, na=False)
    st.dataframe(viols[mask], use_container_width=True)

st.subheader("Cars Registry")
st.dataframe(cars, use_container_width=True)
