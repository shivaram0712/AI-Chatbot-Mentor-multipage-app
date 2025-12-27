import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GEM")

st.set_page_config(page_title="Machine Learning AI Mentor")
st.title("🤖 Machine Learning AI Mentor")

experience = st.session_state.get("experience", "Beginner")
st.write(f"Experience Level: **{experience}**")
st.write("Ask only Machine Learning-related questions.")

# Prompt template (STRICT DOMAIN CONTROL)
prompt = PromptTemplate(
    template="""
You are an AI mentor strictly for Machine Learning.

User experience level: {experience}

Rules:
1. Answer ONLY Machine Learning-related questions.
2. If the question is NOT about Machine Learning, reply exactly:
   "Sorry, I don't know about this question. Please ask something related to the selected module."
3. Do not explain why.
4. Adjust explanation depth based on experience level.
""",
    input_variables=["experience"]
)

# Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

# Session memory
if "chat_ml" not in st.session_state:
    st.session_state["chat_ml"] = []
    system_prompt = prompt.format(experience=experience)
    st.session_state["chat_ml"].append(("system", system_prompt))

# Chat input
user_input = st.chat_input("Ask your Machine Learning question")

if user_input:
    st.session_state["chat_ml"].append(("human", user_input))

    with st.spinner("Thinking..."):
        response = model.invoke(st.session_state["chat_ml"])

    st.session_state["chat_ml"].append(("ai", response.content))

# Display chat
for role, msg in st.session_state["chat_ml"]:
    if role != "system":
        with st.chat_message(role):
            st.write(msg)

# Download chat
if len(st.session_state["chat_ml"]) > 1:
    chat_text = "\n\n".join(
        [f"{r.upper()}: {m}" for r, m in st.session_state["chat_ml"] if r != "system"]
    )

    st.download_button(
        "Download Chat Session",
        chat_text,
        file_name="ml_chat.txt",
        mime="text/plain"
    )
