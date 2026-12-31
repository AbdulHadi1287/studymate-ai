import streamlit as st
from datetime import date
from auth import get_auth_client


def show_planner():

    st.title("📅 Smart Study Planner")
    st.caption("Plan your studies, manage tasks and achieve your goals.")

    user = st.session_state.user
    supabase = get_auth_client()

    # Add New Study Task
    st.subheader("➕ Add New Study Task")

    with st.form("add_study_task", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:

            subject = st.text_input("Subject Name")

            task_title = st.text_input("Study Task")

            study_date = st.date_input(
                "Study Date",
                value=date.today()
            )

        with col2:

            duration = st.number_input(
                "Study Duration (Minutes)",
                min_value=5,
                max_value=1440,
                value=30,
                step=5
            )

            priority = st.selectbox(
                "Priority",
                ["High", "Medium", "Low"],
                index=1
            )

        submitted = st.form_submit_button(
            "➕ Add Study Task",
            type="primary",
            use_container_width=True
        )

        if submitted:

            if not subject.strip() or not task_title.strip():

                st.warning("Please complete all required fields.")

            else:

                try:

                    supabase.table("study_tasks").insert({
                        "user_id": user.id,
                        "subject": subject.strip(),
                        "task_title": task_title.strip(),
                        "study_date": str(study_date),
                        "duration": int(duration),
                        "priority": priority,
                        "status": "Pending"
                    }).execute()

                    st.session_state["planner_notice"] = (
                        "Study task added successfully!"
                    )
                    st.rerun()

                except Exception:

                    st.error("Unable to add study task.")

    if "planner_notice" in st.session_state:
        st.success(st.session_state.pop("planner_notice"))

    st.divider()

    # Fetch Study Tasks
    try:

        response = (
            supabase.table("study_tasks")
            .select("*")
            .eq("user_id", user.id)
            .order("study_date")
            .execute()
        )

        tasks = response.data or []

    except Exception:

        st.error("Unable to load study tasks.")
        return

    # Study Statistics
    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if task["status"] == "Completed"
    )

    pending = total - completed

    total_minutes = sum(
        task["duration"] for task in tasks
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📋 Total Tasks", total)
    col2.metric("✅ Completed", completed)
    col3.metric("⏳ Pending", pending)
    col4.metric("⏱️ Planned Minutes", total_minutes)

    # Study Progress
    st.subheader("📊 Study Progress")

    progress = completed / total if total else 0

    st.progress(progress)

    st.caption(f"{progress * 100:.0f}% Completed")

    st.divider()

    # Filter Tasks
    st.subheader("📚 My Study Tasks")

    selected_filter = st.selectbox(
        "Filter Tasks",
        ["All Tasks", "Pending", "Completed"]
    )

    filtered_tasks = [
        task for task in tasks
        if selected_filter == "All Tasks"
        or task["status"] == selected_filter
    ]

    if not filtered_tasks:

        st.info("No study tasks found.")

    # Display Tasks
    for task in filtered_tasks:

        task_id = task["id"]

        with st.container(border=True):

            st.subheader(task["task_title"])

            st.write("**Subject:**", task["subject"])
            st.write("**Study Date:**", task["study_date"])
            st.write("**Duration:**", task["duration"], "minutes")

            if task["priority"] == "High":
                st.error("🔴 High Priority")

            elif task["priority"] == "Medium":
                st.warning("🟡 Medium Priority")

            else:
                st.success("🟢 Low Priority")

            st.write("**Status:**", task["status"])

            col1, col2 = st.columns(2)

            with col1:

                new_status = (
                    "Completed"
                    if task["status"] == "Pending"
                    else "Pending"
                )

                button_label = (
                    "✅ Mark Completed"
                    if new_status == "Completed"
                    else "↩️ Mark Pending"
                )

                if st.button(
                    button_label,
                    key=f"status_{task_id}"
                ):

                    try:

                        supabase.table("study_tasks").update({
                            "status": new_status
                        }).eq(
                            "id", task_id
                        ).eq(
                            "user_id", user.id
                        ).execute()

                        st.rerun()

                    except Exception:

                        st.error("Unable to update task.")

            with col2:

                if st.button(
                    "🗑️ Delete Task",
                    key=f"delete_{task_id}"
                ):

                    try:

                        supabase.table("study_tasks").delete().eq(
                            "id", task_id
                        ).eq(
                            "user_id", user.id
                        ).execute()

                        st.rerun()

                    except Exception:

                        st.error("Unable to delete task.")

            # Edit Task
            with st.expander("✏️ Edit Task"):

                with st.form(f"edit_{task_id}"):

                    edit_subject = st.text_input(
                        "Subject",
                        value=task["subject"]
                    )

                    edit_title = st.text_input(
                        "Task Title",
                        value=task["task_title"]
                    )

                    edit_date = st.date_input(
                        "Study Date",
                        value=date.fromisoformat(
                            task["study_date"]
                        )
                    )

                    edit_duration = st.number_input(
                        "Duration (Minutes)",
                        min_value=1,
                        max_value=1440,
                        value=task["duration"]
                    )

                    priorities = ["High", "Medium", "Low"]

                    edit_priority = st.selectbox(
                        "Priority",
                        priorities,
                        index=priorities.index(task["priority"])
                    )

                    if st.form_submit_button("💾 Save Changes"):

                        if not edit_subject.strip() or not edit_title.strip():

                            st.warning("Please complete all fields.")

                        else:

                            try:

                                supabase.table("study_tasks").update({
                                    "subject": edit_subject.strip(),
                                    "task_title": edit_title.strip(),
                                    "study_date": str(edit_date),
                                    "duration": int(edit_duration),
                                    "priority": edit_priority
                                }).eq(
                                    "id", task_id
                                ).eq(
                                    "user_id", user.id
                                ).execute()

                                st.rerun()

                            except Exception:

                                st.error("Unable to edit task.")

    st.divider()

    st.caption("Study smarter, not harder!")
    