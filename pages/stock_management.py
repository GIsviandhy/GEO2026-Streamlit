import streamlit as st
import pandas as pd

st.set_page_config(page_title="Stock Management", layout="wide")

if not st.session_state.get("authenticated"):
    st.switch_page("pages/login.py")

st.title("📦 Stock Management")

stock = pd.DataFrame({
    "Material": ["Cotton", "Denim", "Polyester"],
    "Stock (meters)": [120, 80, 200],
    "Status": ["Safe", "Low", "Safe"]
})

st.dataframe(stock, use_container_width=True)

st.divider()

st.subheader("Update Stock")
material = st.selectbox("Material", stock["Material"])
amount = st.number_input("Add / Reduce (meters)", step=1)

if st.button("Update"):
    st.success(f"Stock updated for {material}")
