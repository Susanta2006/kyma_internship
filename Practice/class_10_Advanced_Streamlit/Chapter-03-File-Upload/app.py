import streamlit as st
import pandas as pd

# ==========================================
# Kyma AI Innovations
# AI & RAG Development Course
# Class 10 - Chapter 3
# Topic: File Upload
# ==========================================

st.set_page_config(
    page_title="Kyma AI Assignment Portal",
    page_icon="",
    layout="wide"
)

st.title("Kyma AI Innovations")

st.header("Assignment Submission Portal")

st.write("Upload your assignments and project files.")

st.markdown("---")

# ----------------------------------------
# Student Details
# ----------------------------------------

name = st.text_input("Student Name")

course = st.selectbox(
    "Select Course",
    [
        "Python Programming",
        "Generative AI",
        "Machine Learning",
        "AI & RAG Development"
    ]
)

st.markdown("---")

# ----------------------------------------
# PDF Upload
# ----------------------------------------

st.subheader(" Upload Assignment (PDF)")

pdf_file = st.file_uploader(
    "Choose PDF File",
    type=["pdf"]
)

if pdf_file:

    st.success("Assignment Uploaded Successfully!")

    st.write("File Name :", pdf_file.name)

    st.write("File Size :", round(pdf_file.size / 1024, 2), "KB")

st.markdown("---")

# ----------------------------------------
# Image Upload
# ----------------------------------------

st.subheader(" Upload Student ID Card")

image_file = st.file_uploader(
    "Choose Image",
    type=["png", "jpg", "jpeg"]
)

if image_file:

    st.image(
        image_file,
        caption="Student ID Card",
        width=250
    )

    st.success("Image Uploaded Successfully!")

st.markdown("---")

# ----------------------------------------
# CSV Upload
# ----------------------------------------

st.subheader(" Upload Student Data (CSV)")

csv_file = st.file_uploader(
    "Choose CSV File",
    type=["csv"]
)

if csv_file:

    df = pd.read_csv(csv_file)

    st.success("CSV Uploaded Successfully!")

    st.write("### Student Data")

    st.dataframe(df)

st.markdown("---")

# ----------------------------------------
# Student Summary
# ----------------------------------------

if name:

    st.info(f"""
Student Name : {name}

Course : {course}

Status : Ready for AI Learning 🚀
""")