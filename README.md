🤖 AI Chatbot Mentor
📌 Overview

AI Chatbot Mentor is a domain-specific AI mentoring application built using Streamlit and LangChain.
Unlike general AI chatbots, this system provides focused mentoring by allowing users to select a single learning module and experience level, ensuring accurate and relevant responses only within that domain.

The application demonstrates how prompt templates, domain restriction, session memory, and page routing can be combined to build a controlled educational AI system.

🎯 Objective

The main goals of this project are:

To build a module-restricted AI mentor

To prevent out-of-scope or hallucinated responses

To guide users based on their experience level

To implement real-world prompt engineering concepts

To create a clean, interactive Streamlit-based UI

🧑‍💻 User Flow

User opens the application

User selects:

A learning module (Python / SQL / ML / DL)

Experience level (Beginner / Intermediate / Advanced)

On clicking Start Mentoring, the user is redirected to a dedicated mentor page

The AI mentor:

Answers only domain-related questions

Rejects unrelated questions with a fixed response

Chat history is maintained during the session

📚 Available Learning Modules

Python

SQL

Machine Learning

Deep Learning

Each module runs on a separate page with its own domain-restricted prompt.

🧠 Key Features

✅ Strict domain restriction

✅ Experience-aware explanations

✅ Prompt templates per module

✅ Session-based conversation memory

✅ Multi-page Streamlit architecture

✅ Clean and minimal UI

✅ Beginner-friendly project structure

🏗️ Project Structure
mentor/
│
├── project/
│   ├── main.py              # Home page (module + experience selection)
│   ├── pages/
│   │   ├── python.py        # Python AI Mentor
│   │   ├── sql.py           # SQL AI Mentor
│   │   ├── ml.py            # Machine Learning AI Mentor
│   │   └── dl.py            # Deep Learning AI Mentor
│   ├── req.txt              # Dependencies
│   └── .env                 # API keys (ignored by git)

🛠️ Tech Stack
Layer	Technology
Frontend	Streamlit
AI Framework	LangChain
LLM	Google Gemini 2.5 Flash
Environment	Python
State Management	Streamlit Session State
🧪 Prompt Control Logic

Each mentor page uses a system prompt that:

Restricts responses to the selected domain

Rejects unrelated questions with a fixed message

Adapts explanation depth based on experience level

This simulates real-world domain-specific AI systems.

🚀 How to Run Locally
1️⃣ Clone the repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd mentor/project

2️⃣ Create and activate virtual environment
python -m venv mentor
mentor\Scripts\activate

3️⃣ Install dependencies
pip install -r req.txt

4️⃣ Add API key

Create a .env file:

GOOGLE_API_KEY=your_api_key_here

5️⃣ Run the app
streamlit run main.py

📈 Learning Outcomes

By completing this project, I gained hands-on experience in:

Prompt engineering using LangChain

Designing domain-restricted AI systems

Multi-page Streamlit applications

Session state management

Building educational AI tools

🔮 Future Improvements

Add more domains (Power BI, Generative AI, Agentic AI)

Add chat history download feature

Deploy on Streamlit Cloud

Improve UI with custom styling

👤 Author

Sangem Shiva Ram
AI & Data Enthusiast | Agentic AI Learner

⭐ Final Note

This project focuses on controlled intelligence rather than unrestricted AI, making it suitable for educational and mentoring use cases.
