import streamlit as st
from datetime import date, datetime
from zoneinfo import ZoneInfo
from auth import get_auth_client


def show_reminders():

    st.title("🔔 Deadline Reminders")
    st.caption("Never miss an important academic deadline.")

    user = st.session_state.user
    supabase = get_auth_client()

    try:
        today = datetime.now(
            ZoneInfo("Asia/Karachi")
        ).date()
    except Exception:
        today = date.today()

    deadline_types = [
        "Assignment",
        "Quiz",
        "Exam",
        "Project",
        "Other"
    ]

    priorities = ["High", "Medium", "Low"]

    # Add New Deadline
    st.subheader("➕ Add New Deadline")

    with st.form("add_deadline", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:

            title = st.text_input("Deadline Title")

            subject = st.text_input("Subject Name")

            deadline_type = st.selectbox(
                "Deadline Type",
                deadline_types
            )

        with col2:

            due_date = st.date_input(
                "Due Date",
                value=today
            )

            priority = st.selectbox(
                "Priority",
                priorities,
                index=1
            )

        description = st.text_area(
            "Additional Description (Optional)"
        )

        submitted = st.form_submit_button(
            "➕ Add Deadline",
            type="primary",
            use_container_width=True
        )

        if submitted:

            if not title.strip() or not subject.strip():

                st.warning("Please complete all required fields.")

            else:

                try:

                    supabase.table("deadlines").insert({
                        "user_id": user.id,
                        "title": title.strip(),
                        "subject": subject.strip(),
                        "deadline_type": deadline_type,
                        "due_date": str(due_date),
                        "priority": priority,
                        "description": description.strip(),
                        "status": "Pending"
                    }).execute()

                    st.session_state["deadline_notice"] = (
                        "Deadline added successfully!"
                    )

                    st.rerun()

                except Exception:

                    st.error("Unable to add deadline.")

    if "deadline_notice" in st.session_state:

        st.success(
            st.session_state.pop("deadline_notice")
        )

    st.divider()

    # Fetch Deadlines
    try:

        response = (
            supabase.table("deadlines")
            .select("*")
            .eq("user_id", user.id)
            .order("due_date")
            .execute()
        )

        deadlines = response.data or []

    except Exception:

        st.error("Unable to load deadlines.")
        return

    # Calculate Statistics
    total = len(deadlines)

    completed = sum(
        1 for item in deadlines
        if item["status"] == "Completed"
    )

    overdue = sum(
        1 for item in deadlines
        if item["status"] == "Pending"
        and date.fromisoformat(item["due_date"]) < today
    )

    upcoming = sum(
        1 for item in deadlines
        if item["status"] == "Pending"
        and date.fromisoformat(item["due_date"]) >= today
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📋 Total", total)
    col2.metric("📅 Upcoming", upcoming)
    col3.metric("⚠️ Overdue", overdue)
    col4.metric("✅ Completed", completed)

    # Automatic Alerts
    st.subheader("🚨 Deadline Alerts")

    urgent = [
        item for item in deadlines
        if item["status"] == "Pending"
        and (
            date.fromisoformat(item["due_date"]) - today
        ).days <= 3
    ]

    if not urgent:

        st.success("No urgent or overdue deadlines!")

    else:

        for item in urgent:

            remaining = (
                date.fromisoformat(item["due_date"]) - today
            ).days

            if remaining < 0:

                st.error(
                    f"⚠️ {item['title']} — "
                    f"{abs(remaining)} day(s) overdue!"
                )

            elif remaining == 0:

                st.error(
                    f"🚨 {item['title']} — Due today!"
                )

            else:

                st.warning(
                    f"⏳ {item['title']} — "
                    f"{remaining} day(s) remaining!"
                )

    st.divider()

    # Filter Deadlines
    st.subheader("📚 My Deadlines")

    selected_filter = st.selectbox(
        "Filter Deadlines",
        [
            "All Deadlines",
            "Upcoming",
            "Overdue",
            "Completed"
        ]
    )

    filtered_deadlines = []

    for item in deadlines:

        remaining = (
            date.fromisoformat(item["due_date"]) - today
        ).days

        if selected_filter == "All Deadlines":

            filtered_deadlines.append(item)

        elif selected_filter == "Completed":

            if item["status"] == "Completed":
                filtered_deadlines.append(item)

        elif selected_filter == "Overdue":

            if item["status"] == "Pending" and remaining < 0:
                filtered_deadlines.append(item)

        elif selected_filter == "Upcoming":

            if item["status"] == "Pending" and remaining >= 0:
                filtered_deadlines.append(item)

    if not filtered_deadlines:

        st.info("No deadlines found.")

    # Display Deadlines
    for item in filtered_deadlines:

        deadline_id = item["id"]

        remaining = (
            date.fromisoformat(item["due_date"]) - today
        ).days

        with st.container(border=True):

            st.subheader(item["title"])

            st.write("**Subject:**", item["subject"])
            st.write("**Type:**", item["deadline_type"])
            st.write("**Due Date:**", item["due_date"])
            st.write("**Priority:**", item["priority"])
            st.write("**Status:**", item["status"])

            if item.get("description"):

                st.write(
                    "**Description:**",
                    item["description"]
                )

            # Remaining Days
            if item["status"] == "Completed":

                st.success("✅ Deadline Completed")

            elif remaining < 0:

                st.error(
                    f"⚠️ {abs(remaining)} day(s) overdue"
                )

            elif remaining == 0:

                st.error("🚨 Due Today!")

            elif remaining <= 3:

                st.warning(
                    f"⏳ Only {remaining} day(s) remaining!"
                )

            else:

                st.info(
                    f"📅 {remaining} day(s) remaining"
                )

            col1, col2 = st.columns(2)

            # Update Status
            with col1:

                new_status = (
                    "Completed"
                    if item["status"] == "Pending"
                    else "Pending"
                )

                button_label = (
                    "✅ Mark Completed"
                    if new_status == "Completed"
                    else "↩️ Mark Pending"
                )

                if st.button(
                    button_label,
                    key=f"deadline_status_{deadline_id}"
                ):

                    try:

                        supabase.table("deadlines").update({
                            "status": new_status
                        }).eq(
                            "id", deadline_id
                        ).eq(
                            "user_id", user.id
                        ).execute()

                        st.rerun()

                    except Exception:

                        st.error("Unable to update deadline.")

            # Delete Deadline
            with col2:

                if st.button(
                    "🗑️ Delete Deadline",
                    key=f"deadline_delete_{deadline_id}"
                ):

                    try:

                        supabase.table("deadlines").delete().eq(
                            "id", deadline_id
                        ).eq(
                            "user_id", user.id
                        ).execute()

                        st.rerun()

                    except Exception:

                        st.error("Unable to delete deadline.")

            # Edit Deadline
            with st.expander("✏️ Edit Deadline"):

                with st.form(f"edit_deadline_{deadline_id}"):

                    edit_title = st.text_input(
                        "Deadline Title",
                        value=item["title"]
                    )

                    edit_subject = st.text_input(
                        "Subject Name",
                        value=item["subject"]
                    )

                    edit_type = st.selectbox(
                        "Deadline Type",
                        deadline_types,
                        index=deadline_types.index(
                            item["deadline_type"]
                        )
                    )

                    edit_date = st.date_input(
                        "Due Date",
                        value=date.fromisoformat(
                            item["due_date"]
                        )
                    )

                    edit_priority = st.selectbox(
                        "Priority",
                        priorities,
                        index=priorities.index(
                            item["priority"]
                        )
                    )

                    edit_description = st.text_area(
                        "Description",
                        value=item.get("description") or ""
                    )

                    if st.form_submit_button("💾 Save Changes"):

                        if not edit_title.strip() or not edit_subject.strip():

                            st.warning(
                                "Please complete all required fields."
                            )

                        else:

                            try:

                                supabase.table("deadlines").update({
                                    "title": edit_title.strip(),
                                    "subject": edit_subject.strip(),
                                    "deadline_type": edit_type,
                                    "due_date": str(edit_date),
                                    "priority": edit_priority,
                                    "description": edit_description.strip()
                                }).eq(
                                    "id", deadline_id
                                ).eq(
                                    "user_id", user.id
                                ).execute()

                                st.rerun()

                            except Exception:

                                st.error("Unable to edit deadline.")

    st.divider()

    st.caption("Stay organized. Never miss a deadline!")
