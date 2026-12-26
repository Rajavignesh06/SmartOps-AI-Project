import streamlit as st
from database import get_metrics

st.title("Performance Monitoring")
df = get_metrics(limit=1000)
if df.empty:
    st.info("No data available yet. Start monitoring from the Home page.")
else:
    for metric, label in [("cpu", "CPU usage"), ("ram", "RAM usage"), ("disk", "Disk usage")]:
        st.subheader(label)
        st.line_chart(df.set_index("timestamp")[[metric]], height=220)
    st.subheader("Raw metrics")
    st.dataframe(df, use_container_width=True)
    st.download_button(
        "Download metrics as CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="smartops_metrics.csv",
        mime="text/csv"
    )
