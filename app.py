import streamlit as st
import os
import tempfile
from datetime import datetime

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Agentic RAG",
    page_icon="🤖",
    layout="wide"
)

# =========================
# SESSION STATE
# =========================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "users" not in st.session_state:
    st.session_state.users = {
        "admin": "admin123"
    }

if "vector_ready" not in st.session_state:
    st.session_state.vector_ready = False


# =========================
# AUTH FUNCTIONS
# =========================
def login(username, password):
    users = st.session_state.users

    if username in users and users[username] == password:
        st.session_state.logged_in = True
        st.session_state.username = username
        return True

    return False


def signup(username, password):
    users = st.session_state.users

    if username in users:
        return False

    users[username] = password
    return True


def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.chat_history = []
    st.rerun()


# =========================
# AGENTIC RAG FUNCTIONS
# Replace with your actual notebook logic
# =========================
def process_documents(uploaded_files):

    all_text = ""

    for file in uploaded_files:

        suffix = os.path.splitext(file.name)[1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(file.getbuffer())
            temp_path = tmp.name

        all_text += f"\\nProcessed: {file.name}"

    st.session_state.vector_ready = True

    return "Documents processed successfully."


def ask_agent(question):

    return f"AI Response for: {question}"


# =========================
# SIDEBAR
# =========================
with st.sidebar:

    st.title("🤖 Agentic RAG")

    if st.session_state.logged_in:

        st.success(f"Welcome {st.session_state.username}")

        st.markdown("---")

        st.subheader("📜 Chat History")

        if len(st.session_state.chat_history) == 0:
            st.info("No chats available")

        else:
            for i, item in enumerate(st.session_state.chat_history):

                with st.expander(f"Chat {i+1}"):

                    st.write("**Question:**")
                    st.write(item["question"])

                    st.write("**Answer:**")
                    st.write(item["answer"])

                    st.caption(item["time"])

        st.markdown("---")

        if st.button("Logout"):
            logout()


# =========================
# LOGIN / SIGNUP SCREEN
# =========================
if not st.session_state.logged_in:

    st.title("🔐 Login System")

    tab1, tab2 = st.tabs(["Login", "Create Account"])

    with tab1:

        st.subheader("Login")

        login_user = st.text_input("Username", key="login_user")
        login_pass = st.text_input(
            "Password",
            type="password",
            key="login_pass"
        )

        if st.button("Login"):

            success = login(login_user, login_pass)

            if success:
                st.success("Login Successful")
                st.rerun()

            else:
                st.error("Invalid Username or Password")

    with tab2:

        st.subheader("Create Account")

        signup_user = st.text_input(
            "New Username",
            key="signup_user"
        )

        signup_pass = st.text_input(
            "New Password",
            type="password",
            key="signup_pass"
        )

        if st.button("Create Account"):

            created = signup(signup_user, signup_pass)

            if created:
                st.success("Account Created Successfully")

            else:
                st.error("Username already exists")


# =========================
# MAIN APPLICATION
# =========================
else:

    st.title("🤖 Agentic RAG Chatbot")

    st.subheader("📂 Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload your files",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    col1, col2 = st.columns([1, 5])

    with col1:
        process_btn = st.button("Process Files")

    if process_btn:

        if uploaded_files:

            with st.spinner("Processing documents..."):

                result = process_documents(uploaded_files)

            st.success(result)

        else:
            st.warning("Please upload files first.")

    st.markdown("---")

    st.subheader("💬 Chat")

    if not st.session_state.vector_ready:
        st.info("Upload and process documents first.")

    else:

        user_question = st.chat_input("Ask a question")

        if user_question:

            with st.chat_message("user"):
                st.write(user_question)

            with st.spinner("Thinking..."):

                response = ask_agent(user_question)

            with st.chat_message("assistant"):
                st.write(response)

            st.session_state.chat_history.append(
                {
                    "question": user_question,
                    "answer": response,
                    "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
                }
            )

        for item in st.session_state.chat_history:

            with st.chat_message("user"):
                st.write(item["question"])

            with st.chat_message("assistant"):
                st.write(item["answer"])
