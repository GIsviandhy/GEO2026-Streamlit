import streamlit as st

st.set_page_config(
    page_title="Login | Koprasi Kompanion",
    layout="centered"
)

# -------------------------------
# Header
# -------------------------------
st.markdown(
    """
    <h1 style="text-align:center;">Koprasi Kompanion</h1>
    <p style="text-align:center; color:gray;">admin</p>
    """,
    unsafe_allow_html=True
)

# -------------------------------
# Login Form
# -------------------------------
with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submit = st.form_submit_button("Login")

# -------------------------------
# Login Logic + Redirect
# -------------------------------
if submit:
    if username == "admin" and password == "admin123":
        st.session_state["authenticated"] = True
        st.session_state["user"] = username

        # Redirect to dashboard
        st.switch_page("pages/dashboard.py")
    else:
        st.error("Invalid username or password")
