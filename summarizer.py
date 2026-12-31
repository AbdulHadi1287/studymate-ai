import streamlit as st
from google import genai


def show_summarizer():

    st.title("📝 AI Text Summarizer")

    st.caption("Turn lengthy study material into easy notes")

    st.info(
        "Paste your lecture notes, articles or study material "
        "to generate an AI-powered summary."
    )

    text = st.text_area(
        "Enter your study material",
        height=250,
        placeholder="Paste your text here..."
    )

    col1, col2 = st.columns(2)

    with col1:
        length = st.selectbox(
            "Summary Length",
            ["Short", "Medium", "Detailed"]
        )

    with col2:
        style = st.selectbox(
            "Summary Style",
            [
                "Simple English",
                "Key Points",
                "Exam Preparation Notes",
                "Paragraph Summary"
            ]
        )

    st.caption(f"Total Words: {len(text.split())}")

    if st.button(
        "✨ Generate Summary",
        type="primary",
        use_container_width=True
    ):

        if not text.strip():
            st.warning("Please enter your study material.")

        else:

            with st.spinner("AI is generating your summary..."):

                try:

                    client = genai.Client(
                        api_key=st.secrets["GEMINI_API_KEY"]
                    )

                    prompt = f"""
                    You are StudyMate AI, an academic
                    assistant for university students.

                    Summarize the following study material.

                    Summary length: {length}
                    Summary style: {style}

                    Use clear and simple language.
                    Preserve important information.
                    Do not invent facts.

                    Study material:
                    {text}
                    """

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    if response.text:
                        st.session_state["generated_summary"] = response.text
                        st.success("Summary generated successfully!")
                    else:
                        st.warning("No summary received. Please try again.")

                except Exception as e:

                    st.error("Unable to generate summary.")
                    st.caption(f"Error type: {type(e).__name__}")

    if st.session_state.get("generated_summary"):

        st.divider()

        st.subheader("📚 Your AI Generated Summary")

        st.markdown(st.session_state["generated_summary"])

        st.download_button(
            label="⬇️ Download Summary",
            data=st.session_state["generated_summary"],
            file_name="StudyMate_Summary.txt",
            mime="text/plain",
            use_container_width=True
        )

        if st.button("🗑️ Clear Summary"):
            st.session_state.pop("generated_summary", None)
            st.rerun()

    st.divider()

    st.caption("Powered by Google Gemini")
    st.caption("Developed by Abdul Hadi")