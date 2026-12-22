import streamlit as st
import pandas as pd

from app_model.session import require_login
from app_model.db import connect_database
from app_model.console_records import get_all_records

st.set_page_config(page_title="IT Console", layout="wide")
require_login()

st.title("IT System Monitor")
st.write("Track server performance and assess system health.")

conn = connect_database()
df = get_all_records(conn, "it_records")

# Summary metrics
c1, c2 = st.columns(2)

c1.metric("Average CPU Usage",
          f'{df["CPU_Percent"].mean():.2f}%')
c2.metric("Average Uptime",
          f'{df["Uptime_Percent"].mean():.2f}%')

st.divider()

# Chart
st.subheader("Average CPU Usage by Service")
st.bar_chart(df.groupby("Service")["CPU_Percent"].mean())

# Filter system readings
st.subheader("Explore System Readings")

region = st.selectbox(
    "Select region",
    ["All"] + list(df["Region"].dropna().unique())
)

filtered = df

if region != "All":
    filtered = df[df["Region"] == region]

st.dataframe(filtered, hide_index=True)
st.divider()

# Assess system health
st.subheader("Assess System Health")

if not df.empty:
    row_id = st.selectbox("Select reading ID", df["row_id"])

    record = df[df["row_id"] == row_id].iloc[0]

    if st.button("Assess system"):
        if record["Uptime_Percent"] == 0:
            st.error("Down")
        elif record.isna().any():
            st.warning("Degraded")
        elif (
            record["CPU_Percent"] >= 80
            or record["Memory_Percent"] >= 80
            or record["Disk_Percent"] >= 90
            or record["Response_Time_ms"] >= 500
            or record["Error_Count"] >= 10
            or record["Uptime_Percent"] < 99
        ):
            st.warning("Degraded")
        else:
            st.success("Healthy")

conn.close()