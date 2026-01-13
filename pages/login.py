import streamlit as st

# -------------------------------
# Page config (must be first)
# -------------------------------
st.set_page_config(
    page_title="Login | Koprasi Kompanion",
    page_icon="🔐",
    layout="centered"
)

# -------------------------------
# Styling (optional but clean)
# -------------------------------
st.markdown(
    """
    <style>
    .login-title {
        text-align: center;
        font-size: 36px;
        font-weight: 700;
        margin-bottom: 0px;
    }
    .login-subtitle {
        text-align: center;
        font-size: 18px;
        color: #6b7280;
        margin-bottom: 30px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------------------
# Header
# -------------------------------
st.markdown('<div class="login-title">Koprasi Kompanion</div>', unsafe_allow_html=True)
st.markdown('<div class="login-subtitle">admin</div>', unsafe_allow_html=True)

# -------------------------------
# Login Form
# -------------------------------
with st.form("login_form"):
    username = st.text_input("Username", placeholder="Enter your username")
    password = st.text_input("Password", type="password", placeholder="Enter your password")

    submit = st.form_submit_button("Login")

# -------------------------------
# Login Logic (placeholder)
# -------------------------------
if submit:
    if not username or not password:
        st.error("Please enter both username and password.")
    else:
        # TODO: replace with real authentication logic
        if username == "admin" and password == "admin123":
            st.success("Login successful!")
            st.session_state["authenticated"] = True
            st.session_state["user"] = username
            # st.switch_page("pages/dashboard.py")  # optional
        else:
            st.error("Invalid username or password.")
