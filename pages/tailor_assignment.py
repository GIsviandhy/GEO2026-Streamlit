import streamlit as st
from src.storage import add_assignment, fetch_all

st.title("🧵 Tailor Assignment")

tailor = st.selectbox("Tailor", ["Ayu", "Budi", "Sari"])
pieces = st.number_input("Pieces", min_value=1)
deadline = st.date_input("Deadline")
salary = st.number_input("Salary (Rp)", min_value=0)

if st.button("Send Work Request"):
    add_assignment(tailor, pieces, str(deadline), salary)
    st.success("📨 Work request sent (via WhatsApp bot)")

st.divider()

st.subheader("Assignment Status")
rows = fetch_all()
st.dataframe(rows)
