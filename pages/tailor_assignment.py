import streamlit as st
import pandas as pd

st.set_page_config(page_title="Tailor Assignment", layout="wide")

if not st.session_state.get("authenticated"):
    st.switch_page("pages/login.py")

st.title("🧵 Tailor Assignment")

df = pd.DataFrame({
    "Tailor Name": ["Ayu", "Budi", "Sari"],
    "Current Jobs": [12, 8, 15],
    "Status": ["Busy", "Available", "Busy"]
})

st.dataframe(df, use_container_width=True)

st.divider()

st.subheader("Assign New Job")
tailor = st.selectbox("Select Tailor", df["Tailor Name"])
jobs = st.number_input("Number of Pieces", min_value=1, step=1)

if st.button("Assign"):
    st.success(f"Assigned {jobs} pieces to {tailor}")
