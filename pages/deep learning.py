import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

client = genai.Client()

st.set_page_config(page_title="Deep Learning Mentor", layout="centered")

st.title("🧠 Deep Learning AI Mentor")
st.write("Ask only Deep Learning related questions.")
st.write("Topics: Neural Networks, CNN, RNN, Backpropagation, Transformers, etc.")

SYSTEM_PROMPT = """
You are an expert AI mentor strictly for the domain: Deep Learning.

Rules:
1. Answer ONLY Deep Learning related questions.
2. If the question is NOT related to Deep Learning, reply exactly:
   "Sorry, I don't know about this question. Please ask something related to the selected module."
3. Do not explain why.
4. Be clear, structured, and student-friendly.
"""

if "chat_dl" not in st.session_state:
    st.session_state.chat_dl = []

user_input = st.chat_input("Ask your Deep Learning question")

if user_input:
    st.session_state.chat_dl.append(("user", user_input))

    full_prompt = SYSTEM_PROMPT + "\n\n"
    for role, msg in st.session_state.chat_dl:
        full_prompt += f"{role.upper()}: {msg}\n"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=full_prompt
    )

    st.session_state.chat_dl.append(("assistant", response.text))

# Display chat
for role, msg in st.session_state.chat_dl:
    with st.chat_message("assistant" if role == "assistant" else "user"):
        st.write(msg)

# Download chat
if st.session_state.chat_dl:
    chat_text = "\n\n".join([f"{r.upper()}: {m}" for r, m in st.session_state.chat_dl])

    st.download_button(
        "📥 Download Chat History",
        chat_text,
        file_name="deep_learning_chat.txt",
        mime="text/plain"
    )
