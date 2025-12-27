import streamlit as st

st.set_page_config(page_title="AI Chatbot Mentor", layout="centered")


st.title("🤖 AI Chatbot Mentor")
st.write("Your personalized AI learning assistant")
st.write("Select a module and your experience level to start")


module = st.selectbox(
    "Choose your learning module",
    [
        "Select a module",
        "Python",
        "SQL",
        "Machine Learning",
        "Deep Learning"
    ]
)


experience = st.radio(
    "Select your experience level",
    ["Beginner", "Intermediate", "Advanced"]
)


if st.button("Start Mentoring"):
    if module == "Select a module":
        st.warning("Please select a module to continue.")
    else:
        # Save selections in session
        st.session_state["module"] = module
        st.session_state["experience"] = experience

        page_map = {
            "Python": "python",
            "SQL": "sql",
            "Machine Learning": "ml",
            "Deep Learning": "dl"
        }

        st.switch_page(f"pages/{page_map[module]}.py")






