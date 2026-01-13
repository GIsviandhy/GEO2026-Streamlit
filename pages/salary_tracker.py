import streamlit as st
import pandas as pd

st.set_page_config(page_title="Salary Tracker", layout="wide")

if not st.session_state.get("authenticated"):
    st.switch_page("pages/login.py")

st.title("💰 Salary Tracker")

salary = pd.DataFrame({
    "Tailor Name": ["Ayu", "Budi", "Sari"],
    "Pieces Completed": [120, 95, 140],
    "Salary (Rp)": [2400000, 1900000, 2800000]
})

st.dataframe(salary, use_container_width=True)

st.divider()

st.subheader("Salary Summary")
st.metric("Total Salary Paid", f"Rp {salary['Salary (Rp)'].sum():,}")
