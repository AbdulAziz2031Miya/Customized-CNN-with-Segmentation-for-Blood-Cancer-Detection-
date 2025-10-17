import streamlit as st
from db import login_user
from footer import show_footer
from navbar import navbar

# ---------------------------------------------------------------------
# ⚙️ PAGE CONFIGURATION
# ---------------------------------------------------------------------
st.set_page_config(page_title="Login", page_icon="🔐", layout="wide")

# ---------------------------------------------------------------------
# 🧠 SESSION STATE INITIALIZATION
# ---------------------------------------------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "page" not in st.session_state:
    st.session_state.page = "login"

# ---------------------------------------------------------------------
# 🧭 NAVBAR (if available)
# ---------------------------------------------------------------------
try:
    navbar()
except:
    st.markdown("<h3 style='text-align:center;'>Cancer Detection System</h3>", unsafe_allow_html=True)

# ---------------------------------------------------------------------
# 🔐 LOGIN LOGIC
# ---------------------------------------------------------------------
def show_login_form():
    col1, col2 = st.columns([1.2, 1])  # Left (image), Right (form)

    with col1:
        st.image("assets/cancer_cell.png", use_container_width=True)

    with col2:
        st.title("Login Page")
        st.markdown("Please enter your Username and Password:")

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login_btn = st.form_submit_button("Login")

        if login_btn:
            user = login_user(username, password)
            if user:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.page = "home"
                st.success(f"Welcome, {username} 🎉")
                st.markdown("home")
            else:
                st.error("Invalid Username or Password ❌")

        st.markdown("---")
        st.markdown("[Forgot Password?](#)")
        st.markdown("[Register Now](Registration)")

# ---------------------------------------------------------------------
# 🧩 PAGE HANDLING
# ---------------------------------------------------------------------
if st.session_state.logged_in:
    st.success(f"Welcome back, {st.session_state.username} 👋")
    st.markdown("[Go to Home Page](Home)")
    st.markdown("[Go to Cancer Detection Page](CancerDetection)")
else:
    show_login_form()

# ---------------------------------------------------------------------
# ⚙️ FOOTER
# ---------------------------------------------------------------------
show_footer()
