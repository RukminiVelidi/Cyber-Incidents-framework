import sqlite3
import pandas as pd
import streamlit as st

DB_PATH = "incidents.db"

st.set_page_config(page_title="Cyber Incident Dashboard", layout="wide")

st.title("Cyber Incident Intelligence Dashboard")

# Load data
conn = sqlite3.connect(DB_PATH)
df = pd.read_sql("SELECT * FROM incidents ORDER BY created_at DESC", conn)
conn.close()

# Metrics
st.subheader("Overview")

total = len(df)
high = len(df[df["severity"] == "High/Critical"])
medium = len(df[df["severity"] == "Medium/Low"])

col1, col2, col3 = st.columns(3)
col1.metric("Total Incidents", total)
col2.metric("High / Critical", high)
col3.metric("Medium / Low", medium)

# Filter
st.subheader("Incident Feed")

severity_filter = st.selectbox(
    "Filter by Severity",
    ["All", "High/Critical", "Medium/Low"]
)

if severity_filter != "All":
    df = df[df["severity"] == severity_filter]

# Table
st.dataframe(
    df[["summary", "severity", "confidence", "source", "created_at"]],
    use_container_width=True
)