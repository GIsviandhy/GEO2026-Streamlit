import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(
    page_title="Dashboard | Koprasi Kompanion",
    layout="wide"
)

# -------------------------------
# Auth Guard
# -------------------------------
if not st.session_state.get("authenticated"):
    st.switch_page("pages/login.py")

# -------------------------------
# Header
# -------------------------------
st.markdown(
    """
    <h1 style="margin-bottom:0;">📊 Koprasi Kompanion</h1>
    <p style="color:gray;">Admin Dashboard</p>
    """,
    unsafe_allow_html=True
)

# -------------------------------
# Mock Data (replace later)
# -------------------------------
data = pd.DataFrame({
    "Date": pd.date_range("2024-01-01", periods=7),
    "Jobs Completed": [12, 18, 15, 22, 30, 28, 35]
})

# -------------------------------
# KPI Section
# -------------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Jobs", data["Jobs Completed"].sum())
col2.metric("Avg / Day", round(data["Jobs Completed"].mean(), 1))
col3.metric("Peak Day", data["Jobs Completed"].max())

st.divider()

# -------------------------------
# Visualization
# -------------------------------
st.subheader("📈 Amount of Work Done")

chart = (
    alt.Chart(data)
    .mark_line(point=True)
    .encode(
        x="Date:T",
        y="Jobs Completed:Q",
        tooltip=["Date", "Jobs Completed"]
    )
    .properties(height=350)
)

st.altair_chart(chart, use_container_width=True)

st.divider()

# -------------------------------
# Navigation Tabs
# -------------------------------
tab1, tab2, tab3 = st.tabs(
    ["🧵 Tailor Assignment", "📦 Stock Management", "💰 Salary Tracker"]
)

with tab1:
    st.write("Manage task distribution for tailors.")
    if st.button("Go to Tailor Assignment"):
        st.switch_page("pages/tailor_assignment.py")

with tab2:
    st.write("Monitor fabric & material inventory.")
    if st.button("Go to Stock Management"):
        st.switch_page("pages/stock_management.py")

with tab3:
    st.write("Track wages and payment history.")
    if st.button("Go to Salary Tracker"):
        st.switch_page("pages/salary_tracker.py")