import streamlit as st

# ==========================================
# Kyma AI Innovations
# AI & RAG Development Course
# Class 10 - Final Project
# Kyma AI Student Portal
# ==========================================

st.set_page_config(
    page_title="Kyma AI Student Portal",
    page_icon="",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------

if "name" not in st.session_state:
    st.session_state.name = ""

if "course" not in st.session_state:
    st.session_state.course = ""

# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.title("Kyma AI Portal")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Student Registration",
        "Assignment Upload",
        "AI Assistant",
        "About"
    ]
)

# =====================================================
# HOME
# =====================================================

if page == "Home":

    st.title(" Welcome to Kyma AI Innovations")

    st.subheader("AI & RAG Development Course")

    st.write("""
Welcome to the Kyma AI Student Portal.

This portal is developed using Streamlit.

Students can:

• Register

• Upload Assignments

• Ask AI Questions

• Learn AI Development
""")

# =====================================================
# STUDENT REGISTRATION
# =====================================================

elif page == "Student Registration":

    st.title("🎓 Student Registration")

    name = st.text_input(
        "Student Name",
        value=st.session_state.name
    )

    course = st.selectbox(
        "Select Course",
        [
            "Python Programming",
            "Generative AI",
            "Machine Learning",
            "AI & RAG Development"
        ]
    )

    if st.button("Register"):

        st.session_state.name = name
        st.session_state.course = course

        st.success("Registration Successful!")

    if st.session_state.name:

        st.markdown("---")

        st.write(f" Name : {st.session_state.name}")

        st.write(f" Course : {st.session_state.course}")

# =====================================================
# ASSIGNMENT UPLOAD
# =====================================================

elif page == "Assignment Upload":

    st.title("Assignment Upload")

    file = st.file_uploader(
        "Upload Assignment",
        type=["pdf", "docx", "txt"]
    )

    if file:

        st.success("Assignment Uploaded Successfully!")

        st.write("File Name :", file.name)

        st.write("File Size :", round(file.size/1024,2),"KB")

# =====================================================
# AI ASSISTANT
# =====================================================

elif page == "AI Assistant":

    st.title(" Kyma AI Assistant")

    question = st.text_input(
        "Ask Your Question"
    )

    if st.button("Ask AI"):

        question = question.lower()

        if "python" in question:

            st.success("""
Python is one of the most popular programming languages.

It is widely used for AI,
Machine Learning,
Automation,
Web Development.
""")

        elif "streamlit" in question:

            st.success("""
Streamlit is a Python framework
used to build web applications
very quickly.
""")

        elif "rag" in question:

            st.success("""
RAG stands for Retrieval-Augmented Generation.

It combines LLMs with external knowledge.
""")

        elif "kyma" in question:

            st.success("""
Kyma AI Innovations provides

• AI Coaching

• AI Development

• AI Internship

• AI Consulting
""")

        else:

            st.warning("""
I don't know this answer yet.

 In Class 11,
we'll connect Google Gemini AI
to answer almost every question.
""")

# =====================================================
# ABOUT
# =====================================================

elif page == "About":

    st.title("ℹ About Kyma AI")

    st.write("""
Kyma AI Innovations

AI Education

AI Development

AI Internship

AI Consulting

Visit:

https://kyma-ai.in/
""")

st.markdown("---")

st.info(" Congratulations! You have completed Class 10 - Advanced Streamlit.")