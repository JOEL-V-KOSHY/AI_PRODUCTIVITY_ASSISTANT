import time
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# ----------------------------------
# 1. CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="AI Productivity Assistant",
    page_icon="🤖",
    layout="wide"
)

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini
if API_KEY:
    client = genai.Client(api_key=API_KEY)
else:
    client = None

# ----------------------------------
# 2. CUSTOM STYLING
# ----------------------------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #155eef;
}
.stButton button {
    background-color: #155eef;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# 3. APPLICATION HEADER
# ----------------------------------

st.title("🤖 AI Productivity Assistant")

st.write(
    "Your intelligent companion for coding, "
    "learning, research and productivity."
)

st.divider()

# ----------------------------------
# 4. SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.title("🚀 Navigation")

page = st.sidebar.radio(
    "Select a feature",
    [
        "AI Chat Assistant",
        "Python Code Helper",
        "Notes Summarizer",
        "Study Plan Generator",
        "Research Assistant"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Powered by Google Gemini AI")

# ----------------------------------
# 5. GEMINI RESPONSE FUNCTION
# ----------------------------------


import time

def generate_response(prompt):

    if not client:
        return "API key not found. Check your .env file."

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt
            )

            return response.text

        except Exception as e:

            error_message = str(e)

            if "503" in error_message and attempt < 2:

                time.sleep(3 * (attempt + 1))
                continue

            return f"Gemini API Error: {error_message}"

    return "Gemini is temporarily unavailable. Please try again."

# ----------------------------------
# 6. AI CHAT ASSISTANT
# ----------------------------------

if page == "AI Chat Assistant":

    st.header("💬 AI Chat Assistant")

    question = st.text_area(
        "Ask anything",
        placeholder="Enter your question..."
    )

    if st.button("Generate Answer"):

        if question.strip():
            with st.spinner("Gemini is thinking..."):

                answer = generate_response(question)

            st.subheader("AI Response")
            st.write(answer)

        else:
            st.warning("Please enter a question.")


# ----------------------------------
# 7. PYTHON CODE HELPER
# ----------------------------------

elif page == "Python Code Helper":

    st.header("🐍 Python Code Helper")

    task = st.text_area(
        "Describe the Python program you need",
        placeholder="Example: Create a calculator using Python"
    )

    if st.button("Generate Code"):

        if task.strip():

            prompt = f"""
            You are an expert Python programmer.

            Generate Python code for:
            {task}

            Explain the code step by step.
            """

            with st.spinner("Generating Python code..."):
                answer = generate_response(prompt)

            st.subheader("Generated Code and Explanation")
            st.markdown(answer)

        else:
            st.warning("Please describe your coding task.")


# ----------------------------------
# 8. NOTES SUMMARIZER
# ----------------------------------

elif page == "Notes Summarizer":

    st.header("📝 Notes Summarizer")

    notes = st.text_area(
        "Paste your notes here",
        height=200
    )

    if st.button("Summarize Notes"):

        if notes.strip():

            prompt = f"""
            Summarize these notes.

            Provide:
            1. Short summary
            2. Important points
            3. Key terms

            Notes:
            {notes}
            """

            with st.spinner("Summarizing notes..."):
                answer = generate_response(prompt)

            st.subheader("Summary")
            st.markdown(answer)

        else:
            st.warning("Please enter your notes.")


# ----------------------------------
# 9. STUDY PLAN GENERATOR
# ----------------------------------

elif page == "Study Plan Generator":

    st.header("📚 Study Plan Generator")

    subject = st.text_input("Enter subject")

    days = st.number_input(
        "Number of study days",
        min_value=1,
        max_value=90,
        value=7
    )

    hours = st.number_input(
        "Daily study hours",
        min_value=1,
        max_value=12,
        value=3
    )

    if st.button("Create Study Plan"):

        if subject.strip():

            prompt = f"""
            Create a practical {days}-day study plan.

            Subject: {subject}
            Daily available hours: {hours}

            Include daily topics, practice and revision.
            Present the plan in a table.
            """

            with st.spinner("Creating your study plan..."):
                answer = generate_response(prompt)

            st.subheader("Your Personalized Study Plan")
            st.markdown(answer)

        else:
            st.warning("Please enter a subject.")


# ----------------------------------
# 10. RESEARCH ASSISTANT
# ----------------------------------

elif page == "Research Assistant":

    st.header("🔍 Research Assistant")

    topic = st.text_input(
        "Enter a research topic",
        placeholder="Example: Applications of Machine Learning"
    )

    if st.button("Generate Research"):

        if topic.strip():

            prompt = f"""
            Prepare a structured research overview on:
            {topic}

            Include:
            1. Introduction
            2. Key concepts
            3. Five practical applications
            4. Advantages
            5. Challenges
            6. Conclusion

            Do not invent references or citations.
            """

            with st.spinner("Researching your topic..."):
                answer = generate_response(prompt)

            st.subheader("Research Overview")
            st.markdown(answer)

        else:
            st.warning("Please enter a research topic.")


# ----------------------------------
# 11. FOOTER
# ----------------------------------

st.divider()

st.caption(
    "AI Productivity Assistant | Built with Python, "
    "Streamlit and Google Gemini API"
)
