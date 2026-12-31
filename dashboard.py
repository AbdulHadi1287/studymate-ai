import streamlit as st
from datetime import datetime
from auth import logout_student, get_auth_client
from courses import show_courses
from chatbot import show_chatbot
from summarizer import show_summarizer
from planner import show_planner
from reminders import show_reminders


def show_dashboard():

    user = st.session_state.user
    metadata = user.user_metadata or {}
    name = metadata.get("full_name") or "Student"

    # Sidebar Navigation
    with st.sidebar:

        st.title("🎓 StudyMate AI")
        st.caption("Your Smart Academic Assistant")

        st.divider()
        st.success(f"Welcome, {name}")

        page = st.radio(
            "Navigation",
            [
                "🏠 Dashboard",
                "👤 Student Profile",
                "📚 Course Management",
                "🤖 AI Academic Chatbot",
                "📝 AI Text Summarizer",
                "📅 Smart Study Planner",
                "🔔 Deadline Reminders"
            ]
        )

        st.divider()

        if st.button("🚪 Logout", use_container_width=True):

            try:

                logout_student()

                st.session_state.user = None

                st.session_state.pop("academic_messages", None)
                st.session_state.pop("generated_summary", None)
                st.session_state.pop("planner_notice", None)
                st.session_state.pop("deadline_notice", None)

                st.rerun()

            except Exception:

                st.error("Logout failed. Please try again.")

        st.caption("Developed by Abdul Hadi")

    # Main Dashboard
    if page == "🏠 Dashboard":

        st.title(f"Welcome, {name}! 👋")

        st.subheader("Your Personal Academic Workspace")

        st.caption(
            datetime.now().strftime("%A, %d %B %Y")
        )

        st.success("Learn Smarter, Achieve More!")

        # Get Total Courses
        try:

            supabase = get_auth_client()

            response = (
                supabase.table("courses")
                .select("id", count="exact")
                .eq("user_id", user.id)
                .execute()
            )

            total_courses = response.count or 0

        except Exception:

            total_courses = "Unavailable"

        # Get Total Study Tasks
        try:

            supabase = get_auth_client()

            response = (
                supabase.table("study_tasks")
                .select("id", count="exact")
                .eq("user_id", user.id)
                .execute()
            )

            total_tasks = response.count or 0

        except Exception:

            total_tasks = "Unavailable"

        # Get Total Deadlines
        try:

            supabase = get_auth_client()

            response = (
                supabase.table("deadlines")
                .select("id", count="exact")
                .eq("user_id", user.id)
                .execute()
            )

            total_deadlines = response.count or 0

        except Exception:

            total_deadlines = "Unavailable"

        st.divider()

        col1, col2, col3 = st.columns(3)

        col1.metric("📚 Total Courses", total_courses)
        col2.metric("📋 Study Tasks", total_tasks)
        col3.metric("🔔 Deadlines", total_deadlines)

        st.divider()

        st.header("🚀 Explore Your Features")

        col1, col2 = st.columns(2)

        with col1:

            with st.container(border=True):

                st.subheader("👤 Student Profile")
                st.write("View your personal information.")

            with st.container(border=True):

                st.subheader("📚 Course Management")
                st.write("Add, edit and manage your courses.")

            with st.container(border=True):

                st.subheader("🤖 AI Academic Chatbot")
                st.write("Get help with academic questions.")

        with col2:

            with st.container(border=True):

                st.subheader("📝 AI Text Summarizer")
                st.write("Convert long notes into short summaries.")

            with st.container(border=True):

                st.subheader("📅 Smart Study Planner")
                st.write("Organize your daily study schedule.")

            with st.container(border=True):

                st.subheader("🔔 Deadline Reminders")
                st.write("Keep track of important deadlines.")

        st.divider()

        st.info(
            "Success starts with small steps. "
            "Keep learning and keep growing!"
        )

    # Student Profile
    elif page == "👤 Student Profile":

        st.title("👤 Student Profile")

        with st.container(border=True):

            st.write("**Full Name:**", name)
            st.write("**Email Address:**", user.email)

            st.success("Student account is active.")

    # Course Management
    elif page == "📚 Course Management":

        show_courses()

    # AI Academic Chatbot
    elif page == "🤖 AI Academic Chatbot":

        show_chatbot()

    # AI Text Summarizer
    elif page == "📝 AI Text Summarizer":

        show_summarizer()

    # Smart Study Planner
    elif page == "📅 Smart Study Planner":

        show_planner()

    # Deadline Reminders
    elif page == "🔔 Deadline Reminders":

        show_reminders()

    st.divider()

    st.caption(
        "© 2026 StudyMate AI "
    )