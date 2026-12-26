import streamlit as st
from database import get_metrics, get_alerts, clear_data

st.title("Monitoring History")
df = get_metrics(limit=2000)
if df.empty:
    st.info("No history available yet.")
else:
    st.dataframe(df, use_container_width=True)
    st.download_button(
        "Export history (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="smartops_history.csv",
        mime="text/csv"
    )

st.subheader("Alert history")
alerts = get_alerts(limit=500)
if alerts.empty:
    st.info("No alerts available.")
else:
    st.dataframe(alerts, use_container_width=True)

st.warning("Clearing data permanently deletes the local monitoring history and alerts.")
if st.button("Clear all stored data", type="secondary"):
    clear_data()
    st.success("Stored data cleared. Refresh this page.")
