import streamlit as st
from auth import get_auth_client


def show_courses():

    st.title("📚 Course Management")
    st.caption("Manage and organize your academic courses")

    supabase = get_auth_client()

    # Add New Course
    with st.expander("➕ Add New Course", expanded=True):

        with st.form("add_course_form", clear_on_submit=True):

            course_name = st.text_input("Course Name")
            course_code = st.text_input("Course Code")
            teacher_name = st.text_input("Teacher Name")

            submitted = st.form_submit_button(
                "Add Course",
                use_container_width=True
            )

            if submitted:

                if not course_name.strip() or not course_code.strip():
                    st.warning("Please enter course name and code.")

                else:
                    try:
                        supabase.table("courses").insert({
                            "course_name": course_name.strip(),
                            "course_code": course_code.strip(),
                            "teacher_name": teacher_name.strip()
                        }).execute()

                        st.session_state.course_message = "Course added successfully!"
                        st.rerun()

                    except Exception as e:
                        st.error(f"Unable to add course: {e}")

    if "course_message" in st.session_state:
        st.success(st.session_state.pop("course_message"))

    st.divider()

    # Display Saved Courses
    st.header("📖 My Courses")

    try:
        response = (
            supabase.table("courses")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )

        courses = response.data or []

        st.metric("Total Courses", len(courses))

        if not courses:
            st.info("No courses added yet. Add your first course.")

        for course in courses:

            with st.container(border=True):

                st.subheader(course["course_name"])
                st.write("**Course Code:**", course["course_code"])
                st.write(
                    "**Teacher:**",
                    course.get("teacher_name") or "Not assigned"
                )

                # Edit Course
                with st.expander("✏️ Edit Course"):

                    with st.form(f"edit_{course['id']}"):

                        new_name = st.text_input(
                            "Course Name",
                            value=course["course_name"]
                        )

                        new_code = st.text_input(
                            "Course Code",
                            value=course["course_code"]
                        )

                        new_teacher = st.text_input(
                            "Teacher Name",
                            value=course.get("teacher_name") or ""
                        )

                        if st.form_submit_button("Save Changes"):

                            if not new_name.strip() or not new_code.strip():
                                st.warning("Name and code are required.")

                            else:
                                supabase.table("courses").update({
                                    "course_name": new_name.strip(),
                                    "course_code": new_code.strip(),
                                    "teacher_name": new_teacher.strip()
                                }).eq("id", course["id"]).execute()

                                st.session_state.course_message = "Course updated successfully!"
                                st.rerun()

                # Delete Course
                with st.expander("🗑️ Delete Course"):

                    confirm = st.checkbox(
                        "Confirm deletion",
                        key=f"confirm_{course['id']}"
                    )

                    if st.button(
                        "Delete Course",
                        key=f"delete_{course['id']}",
                        disabled=not confirm
                    ):

                        supabase.table("courses").delete().eq(
                            "id", course["id"]
                        ).execute()

                        st.session_state.course_message = "Course deleted successfully!"
                        st.rerun()

    except Exception as e:
        st.error(f"Course operation failed: {e}")

    st.divider()
    st.caption("StudyMate AI | Developed by Abdul Hadi")