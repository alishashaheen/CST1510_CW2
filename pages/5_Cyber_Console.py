import streamlit as st

from app_model.session import require_login
from app_model.db import connect_database
from app_model.console_records import get_all_records

st.set_page_config(page_title="Cyber Console", layout="wide")
require_login()

st.title("Cyber Threat Monitor")
st.write("Monitor security events and assess potential threats.")

conn = connect_database()
df = get_all_records(conn, "cyber_records")

# Summary metrics
c1, c2 = st.columns(2)

c1.metric("Total Security Logs", len(df))
c2.metric("Active Incidents",
          (df["Incident_Status"] == "Active incident").sum())

st.divider()

# Chart
st.subheader("Threat Severity")
st.bar_chart(df["Severity"].value_counts())

# Filter security logs
st.subheader("Explore Security Logs")

severity = st.selectbox(
    "Select severity",
    ["All", "Low", "Medium", "High"]
)

filtered = df

if severity != "All":
    filtered = df[df["Severity"] == severity]

st.dataframe(filtered, hide_index=True)
st.divider()

# Assess a security log
st.subheader("Assess a Security Log")

if not df.empty:
    row_id = st.selectbox("Select record ID", df["row_id"])
    record = df[df["row_id"] == row_id].iloc[0]

    if st.button("Assess incident"):
        if record["Severity"] == "High" and record["Action"] != "Blocked":
            st.error("Active incident")
        elif record["Severity"] in ["High", "Medium"] or record["Attempts"] >= 5:
            st.warning("Suspicious")
        else:
            st.success("Normal")

conn.close()