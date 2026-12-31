import streamlit as st
from supabase import create_client


def get_auth_client():
    if "auth_client" not in st.session_state:
        st.session_state.auth_client = create_client(
            st.secrets["SUPABASE_URL"],
            st.secrets["SUPABASE_KEY"]
        )
    return st.session_state.auth_client


def register_student(name, email, password):
    return get_auth_client().auth.sign_up({
        "email": email,
        "password": password,
        "options": {
            "data": {"full_name": name}
        }
    })


def login_student(email, password):
    return get_auth_client().auth.sign_in_with_password({
        "email": email,
        "password": password
    })


def logout_student():
    return get_auth_client().auth.sign_out()