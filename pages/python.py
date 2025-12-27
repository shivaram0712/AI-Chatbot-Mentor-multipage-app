import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GEM")

st.title("🐍 Python AI Mentor")

experience = st.session_state.get("experience", "Beginner")
st.write(f"Experience Level: **{experience}**")

prompt = PromptTemplate(
    template="""
You are a Python mentor for a {experience} learner.

Rules:
1. Answer ONLY Python-related questions.
2. If question is NOT Python-related, reply exactly:
   Sorry, I can't answer this. Please ask Python-related questions only.
3. Keep explanations simple and clear.
""",
    input_variables=["experience"]
)

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.chat_input("Ask your Python question")

if user_input:
    final_prompt = prompt.format(experience=experience) + "\nQuestion: " + user_input
    response = model.invoke(final_prompt)

    st.session_state.chat.append(("You", user_input))
    st.session_state.chat.append(("AI", response.content))

for role, msg in st.session_state.chat:
    with st.chat_message(role.lower()):
        st.write(msg)

if st.session_state.chat:
    history = "\n\n".join([f"{r}: {m}" for r, m in st.session_state.chat])
    st.download_button(
        "Download Chat",
        history,
        file_name="python_chat.txt"
    )
