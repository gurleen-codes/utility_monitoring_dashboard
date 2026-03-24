import sqlite3
import pandas as pd
import streamlit as st
from pathlib import Path

DB_PATH= Path("db/analytics.db")
st.set_page_config(page_title="Utility Dashboard QA Demo", layout="wide")
st.title("Utility Monitoring Dashboard")

conn= sqlite3.connect(DB_PATH)

regions_df = pd.read_sql("SELECT DISTINCT region FROM clean_meter_data ORDER BY region", conn)
regions = ["All"] + regions_df["region"].tolist()
selected_region= st.selectbox("Select Region", regions)

if selected_region == "All":
    query = """
        SELECT
            ROUND(SUM(kwh_usage), 2) AS total_kwh,
            COUNT(DISTINCT CASE WHEN device_status='active' THEN meter_id END) AS active_devices,
            COUNT(CASE WHEN event_type='fault' THEN 1 END) AS fault_events,
            ROUND(AVG(voltage), 2) AS avg_voltage
        FROM clean_meter_data
    """
else:
    query = f"""
        SELECT
            ROUND(SUM(kwh_usage), 2) AS total_kwh,
            COUNT(DISTINCT CASE WHEN device_status='active' THEN meter_id END) AS active_devices,
            COUNT(CASE WHEN event_type='fault' THEN 1 END) AS fault_events,
            ROUND(AVG(voltage), 2) AS avg_voltage
        FROM clean_meter_data
        WHERE region = '{selected_region}'
    """

metrics= pd.read_sql(query, conn).iloc[0]
col1, col2, col3, col4= st.columns(4)
col1.metric("Total kwh", metrics["total_kwh"])
col2.metric("Active Devices", int(metrics["active_devices"]))
col3.metric("Fault Events", int(metrics["fault_events"]))
col4.metric("Average Voltage", metrics["avg_voltage"])

detail_query = "SELECT region, meter_id, timestamp, kwh_usage, voltage, event_type, device_status FROM clean_meter_data"
if selected_region != "All":
    detail_query += f" WHERE region = '{selected_region}'"

st.subheader("Clean Data Preview")
st.dataframe(pd.read_sql(detail_query, conn))

conn.close()