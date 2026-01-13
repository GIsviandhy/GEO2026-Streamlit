import streamlit as st

st.set_page_config(page_title="Koprasi Kompanion")

if not st.session_state.get("authenticated"):
    st.switch_page("pages/login.py")
else:
    st.switch_page("pages/dashboard.py")
