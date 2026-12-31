import streamlit as st
from auth import register_student, login_student


def show_login():

    st.title("🎓 StudyMate AI")
    st.subheader("Smart Student Assistance System")
    st.caption("Learn Smarter, Achieve More!")

    st.divider()

    login_tab, register_tab = st.tabs([
        "🔐 Student Login",
        "📝 Create Account"
    ])

    # Student Login
    with login_tab:

        st.markdown("### Welcome Back!")

        with st.form("login_form"):

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            submitted = st.form_submit_button(
                "Sign In",
                use_container_width=True
            )

            if submitted:

                if not email.strip() or not password:
                    st.warning("Please fill all fields.")

                else:
                    try:
                        with st.spinner("Signing in..."):

                            response = login_student(
                                email.strip(), password
                            )

                        if response.session:
                            st.session_state.user = response.user
                            st.success("Login successful!")
                            st.rerun()

                        else:
                            st.warning(
                                "Please verify your email."
                            )

                    except Exception as e:
                        st.error(
                            f"Login failed: {e}"
                        )

    # Student Registration
    with register_tab:

        st.markdown("### Create Your Student Account")

        with st.form("register_form"):

            name = st.text_input(
                "Full Name",
                placeholder="Enter your full name"
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Create Password",
                type="password",
                placeholder="Minimum 8 characters"
            )

            confirm = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter your password"
            )

            submitted = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

            if submitted:

                if not name.strip() or not email.strip() or not password:
                    st.warning("Please fill all fields.")

                elif "@" not in email or "." not in email.split("@")[-1]:
                    st.warning("Enter a valid email address.")

                elif len(password) < 8:
                    st.warning(
                        "Password must contain at least 8 characters."
                    )

                elif password != confirm:
                    st.error("Passwords do not match.")

                else:
                    try:
                        with st.spinner("Creating your account..."):

                            response = register_student(
                                name.strip(),
                                email.strip(),
                                password
                            )

                        if response.session:
                            st.session_state.user = response.user
                            st.success("Account created successfully!")
                            st.rerun()

                        elif response.user:
                            st.success("Registration request successful!")
                            st.info(
                                "Check your email for the confirmation link."
                            )

                        else:
                            st.warning(
                                "Registration could not be completed."
                            )

                    except Exception as e:
                        st.error(
                            f"Registration failed: {e}"
                        )

    st.divider()
    st.caption("Developed by Abdul Hadi")