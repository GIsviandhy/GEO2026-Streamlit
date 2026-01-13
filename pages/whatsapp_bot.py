import streamlit as st
from src.storage import fetch_all, update_status

st.set_page_config(layout="centered")
st.title("📱 WhatsApp Bot Simulator")

rows = fetch_all()

pending = [r for r in rows if r[5] == "PENDING"]

if not pending:
    st.info("No new work requests.")
else:
    for r in pending:
        st.markdown(
            f"""
            🧵 **New Work Assignment**
            
            Tailor: {r[1]}  
            Pieces: {r[2]}  
            Deadline: {r[3]}  
            Salary: Rp {r[4]:,}
            """
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("✅ Accept", key=f"a{r[0]}"):
                update_status(r[0], "ACCEPTED")
                st.success("You accepted this job")

        with col2:
            if st.button("❌ Decline", key=f"d{r[0]}"):
                update_status(r[0], "DECLINED")
                st.warning("You declined this job")

        st.divider()
