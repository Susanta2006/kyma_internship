import streamlit as st

# ==========================================
# Kyma AI Innovations
# AI & RAG Development Course
# Class 10 - Chapter 2
# Topic: Student Dashboard
# ==========================================

st.set_page_config(
    page_title="Kyma AI Student Dashboard",
    page_icon="",
    layout="wide"
)

st.title(" Kyma AI Innovations")

st.header("Student Learning Dashboard")

st.write("Track your AI learning journey.")

# ------------------------------------
# Session State
# ------------------------------------

if "study_hours" not in st.session_state:
    st.session_state.study_hours = 0

if "projects" not in st.session_state:
    st.session_state.projects = 0

if "assignments" not in st.session_state:
    st.session_state.assignments = 0

# ------------------------------------
# Student Information
# ------------------------------------

name = st.text_input("Student Name")

course = st.selectbox(
    "Choose Course",
    [
        "Python Programming",
        "Generative AI",
        "Machine Learning",
        "AI & RAG Development"
    ]
)

st.markdown("---")

# ------------------------------------
# Update Dashboard
# ------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    if st.button(" Study 1 Hour"):
        st.session_state.study_hours += 1

with col2:
    if st.button(" Complete Project"):
        st.session_state.projects += 1

with col3:
    if st.button(" Submit Assignment"):
        st.session_state.assignments += 1

st.markdown("---")

st.subheader(" Student Progress")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "Study Hours",
        st.session_state.study_hours
    )

with c2:
    st.metric(
        "Projects Completed",
        st.session_state.projects
    )

with c3:
    st.metric(
        "Assignments Submitted",
        st.session_state.assignments
    )

st.markdown("---")

progress = min(st.session_state.study_hours * 10, 100)

st.write("### Course Completion")

st.progress(progress)

st.write(f"{progress}% Completed")

st.markdown("---")

if progress >= 100:
    st.success(" Congratulations! Course Completed.")

elif progress >= 50:
    st.info(" Great Progress! Keep Learning.")

else:
    st.warning(" Keep Practicing Every Day.")

st.markdown("---")

if name:

    st.write(f" Welcome {name}")

    st.write(f" Course : {course}")