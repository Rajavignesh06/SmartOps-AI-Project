import streamlit as st
from database import get_metrics

st.title("Dashboard Overview")
df = get_metrics(limit=500)
if df.empty:
    st.info("No monitoring data yet. Open the Home page and leave it running.")
else:
    latest = df.iloc[-1]
    a, b, c = st.columns(3)
    a.metric("Latest CPU", f'{latest["cpu"]:.1f}%')
    b.metric("Latest RAM", f'{latest["ram"]:.1f}%')
    c.metric("Latest Disk", f'{latest["disk"]:.1f}%')
    st.line_chart(df.set_index("timestamp")[["cpu", "ram", "disk"]])
    st.dataframe(df.tail(20), use_container_width=True)
