import streamlit as st
from database import get_metrics, get_alerts

st.title("AI Anomaly Detection")
st.write(
    "SmartOps first checks high-usage thresholds. After at least 30 real "
    "historical readings are collected, it also uses an IsolationForest model "
    "to identify unusual CPU, RAM, and disk patterns."
)
df = get_metrics(limit=1000)
if df.empty:
    st.info("No readings yet. Keep the Home page open to collect data.")
else:
    anomalies = df[df["status"] == "ANOMALY"]
    st.metric("Anomaly readings recorded", len(anomalies))
    if anomalies.empty:
        st.success("No anomaly readings have been recorded.")
    else:
        st.dataframe(anomalies[["timestamp", "cpu", "ram", "disk", "reasons"]],
                     use_container_width=True)

st.subheader("Recent alerts")
alerts = get_alerts(limit=100)
if alerts.empty:
    st.info("No alerts recorded.")
else:
    st.dataframe(alerts, use_container_width=True)
