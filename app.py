import streamlit as st
from login import show_login
from dashboard import show_dashboard
from styles import apply_styles

# Page Configuration
st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="auto"
)

# Apply Professional UI Design
apply_styles()

# Initialize Session State
if "user" not in st.session_state:
    st.session_state.user = None

# Application Navigation
if st.session_state.user is None:
    show_login()
else:
    show_dashboard()