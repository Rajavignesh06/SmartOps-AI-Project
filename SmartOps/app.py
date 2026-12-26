
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from pathlib import Path

from monitor import get_system_metrics

# Page configuration
st.set_page_config(
    page_title="SmartOps AI",
    page_icon="⚡",
    layout="wide"
)

# Load CSS if available
css_path = Path(__file__).parent / "style.css"

if css_path.exists():
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# Title
st.title("⚡ SmartOps AI")
st.subheader("Intelligent IT Operations Monitoring System")

st.divider()

# Refresh button
col1, col2 = st.columns([4, 1])

with col1:
    st.write("Monitor your computer's system performance.")

with col2:
    refresh = st.button("🔄 Refresh Data")

# Collect metrics
metrics = get_system_metrics()

# Current time
st.caption(
    "Last updated: " + datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)

st.divider()

# Performance metrics
st.subheader("System Performance")

col1, col2, col3 = st.columns(3)

col1.metric(
    "CPU Usage",
    f"{metrics['CPU Usage']}%"
)

col2.metric(
    "RAM Usage",
    f"{metrics['RAM Usage']}%"
)

col3.metric(
    "Disk Usage",
    f"{metrics['Disk Usage']}%"
)

st.divider()

# Network metrics
st.subheader("Network Statistics")

col4, col5 = st.columns(2)

col4.metric(
    "Data Sent",
    f"{metrics['Network Sent']} MB"
)

col5.metric(
    "Data Received",
    f"{metrics['Network Received']} MB"
)

st.divider()

# Performance chart
st.subheader("System Resource Usage")

chart_data = pd.DataFrame({
    "Resource": ["CPU", "RAM", "Disk"],
    "Usage": [
        metrics["CPU Usage"],
        metrics["RAM Usage"],
        metrics["Disk Usage"]
    ]
})

fig = px.bar(
    chart_data,
    x="Resource",
    y="Usage",
    color="Resource",
    range_y=[0, 100],
    title="Current Resource Utilization"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# AI analysis
st.subheader("🤖 SmartOps AI Analysis")

cpu = metrics["CPU Usage"]
ram = metrics["RAM Usage"]
disk = metrics["Disk Usage"]

if cpu > 90 or ram > 90 or disk > 95:

    st.error(
        "⚠️ High resource usage detected! "
        "Please investigate your system."
    )

elif cpu > 75 or ram > 75 or disk > 85:

    st.warning(
        "⚠️ Resource usage is higher than usual. "
        "Monitor your system."
    )

else:

    st.success(
        "✅ Your system resources are currently "
        "within normal monitoring thresholds."
    )

st.caption(
    "Note: These are threshold-based warnings, "
    "not machine-learning predictions."
)

st.divider()

st.caption("SmartOps AI | Intelligent System Monitoring")
