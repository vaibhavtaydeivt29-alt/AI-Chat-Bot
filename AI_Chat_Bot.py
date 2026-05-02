import streamlit as st

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="AI Chat Bot",
    page_icon="🤖"
)

# -------------------- SESSION STATE --------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -------------------- TITLE --------------------
st.title("🤖 AI Chat Bot")
st.write("Welcome to AI Chat Bot")

# -------------------- USER INPUT --------------------
user = st.text_input("Human:")

if st.button("Send"):

    if user:
        user = user.lower()

        # Save user message
        st.session_state.messages.append(("Human", user))

        # Bot responses
        if user in ["hii", "hello", "he", "hey"]:
            response = """Hii Human! How are you?
How can I help you?"""

        elif "python" in user:
            response = """Python is a high-level, general-purpose programming language.
It supports object-oriented, procedural, and functional programming."""

        elif "data science" in user:
            response = """Data Science is a field that uses scientific methods,
algorithms, and systems to extract insights from data."""

        elif user in ["yes", "no"]:
            response = "Thank you Human, for valuable feedback!"

        elif user in ["exit", "end", "close", "terminate", "bye"]:
            response = "Bye bye Human, Have a great day!"

        else:
            response = "This is not in my domain. Try another prompt."

        # Save bot response
        st.session_state.messages.append(("Bot", response))

# -------------------- CHAT DISPLAY --------------------
st.subheader("Chat History")

for sender, message in st.session_state.messages:
    if sender == "Human":
        st.write(f"🧑 {sender}: {message}")
    else:
        st.write(f"🤖 {sender}: {message}")