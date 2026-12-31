import streamlit as st
from google import genai


def show_chatbot():

    st.title("🤖 AI Academic Chatbot")
    st.caption("Your Personal AI Study Assistant")

    st.info(
        "Ask academic questions, understand difficult "
        "topics, and prepare for exams."
    )

    if "academic_messages" not in st.session_state:
        st.session_state.academic_messages = []

    if st.button("🗑️ Clear Chat"):
        st.session_state.academic_messages = []
        st.rerun()

    for message in st.session_state.academic_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask your academic question..."
    )

    if question:

        st.session_state.academic_messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("StudyMate AI is thinking..."):

                try:
                    client = genai.Client(
                        api_key=st.secrets["GEMINI_API_KEY"]
                    )

                    prompt = (
                        "You are StudyMate AI, a professional "
                        "academic assistant for university students. "
                        "Explain concepts in simple language, "
                        "with headings, examples and key points. "
                        "Help students prepare for examinations.\n\n"
                        + question
                    )

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    answer = response.text

                    if not answer:
                        answer = "Please try another question."

                    st.markdown(answer)

                    st.session_state.academic_messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(
                        "AI service is temporarily unavailable."
                    )
                    st.caption(
                        f"Error type: {type(e).__name__}"
                    )

    st.divider()
    st.caption("Powered by Google Gemini")
    st.caption("Developed by Abdul Hadi")