import streamlit as st

st.set_page_config(
    page_title="Dashboard | Koprasi Kompanion",
    layout="wide"
)

# -------------------------------
# Auth Guard
# -------------------------------
if not st.session_state.get("authenticated"):
    st.warning("Please login first.")
    st.switch_page("pages/login.py")

# -------------------------------
# Dashboard Content
# -------------------------------
st.title("Dashboard")
st.write(f"Welcome, {st.session_state.get('user')}")
