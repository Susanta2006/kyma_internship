import streamlit as st

# ==========================================
# Kyma AI Innovations
# AI & RAG Development Course
# Class 10 - Chapter 1
# Topic: Session State
# ==========================================

st.set_page_config(
    page_title="Kyma AI Student Login",
    page_icon="",
    layout="centered"
)

st.title("Kyma AI Innovations")

st.header("AI & RAG Development Course")

st.subheader("Chapter 1 - Session State")

st.write("### Student Login Portal")

# ------------------------------------------
# Create Session State Variables
# ------------------------------------------

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

if "course" not in st.session_state:
    st.session_state.course = ""

# ------------------------------------------
# Student Details
# ------------------------------------------

name = st.text_input(
    "Enter Your Name",
    value=st.session_state.student_name
)

course = st.selectbox(
    "Select Your Course",
    [
        "Python Programming",
        "Generative AI",
        "Machine Learning",
        "AI & RAG Development"
    ]
)

# ------------------------------------------
# Login Button
# ------------------------------------------

if st.button("Login"):

    st.session_state.student_name = name
    st.session_state.course = course

    st.success("Login Successful!")

# ------------------------------------------
# Display Stored Data
# ------------------------------------------

if st.session_state.student_name:

    st.markdown("---")

    st.header("🎓 Student Dashboard")

    st.write(
        f" Welcome **{st.session_state.student_name}**"
    )

    st.write(
        f"Selected Course : **{st.session_state.course}**"
    )

# ------------------------------------------
# Logout
# ------------------------------------------

if st.button("Logout"):

    st.session_state.student_name = ""
    st.session_state.course = ""

    st.success("Logged Out Successfully!")

    st.rerun()

# ------------------------------------------
# Session State Demo
# ------------------------------------------

st.markdown("---")

st.info(
    "Try changing your name and click Login again.\n\n"
    "Notice how Streamlit remembers your data using Session State."
)