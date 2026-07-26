import streamlit as st

# ==========================================
# Kyma AI Innovations
# AI & RAG Development Course
# Class 10 - Chapter 4
# Topic: Kyma AI Virtual Assistant
# ==========================================

st.set_page_config(
    page_title="Kyma AI Assistant",
    page_icon="",
    layout="centered"
)

st.title(" Kyma AI Virtual Assistant")

st.write("Ask simple questions about Kyma AI.")

st.markdown("---")

question = st.text_input(
    "Ask Your Question"
)

if st.button("Ask AI"):

    if question == "":
        st.warning("Please enter a question.")

    elif "python" in question.lower():

        st.success("""
Python is one of the easiest programming languages.

At Kyma AI Innovations, Python is used for:

• AI Development

• Machine Learning

• Data Science

• Web Applications
""")

    elif "streamlit" in question.lower():

        st.success("""
Streamlit helps us build web applications using only Python.

It is fast, simple, and beginner-friendly.
""")

    elif "machine learning" in question.lower():

        st.success("""
Machine Learning allows computers to learn from data and make predictions without being explicitly programmed.
""")

    elif "rag" in question.lower():

        st.success("""
RAG stands for Retrieval-Augmented Generation.

It combines document retrieval with Large Language Models to provide more accurate answers.
""")

    elif "kyma" in question.lower():

        st.success("""
Kyma AI Innovations provides AI education, AI development, AI consulting, and internship programs for students.
""")

    else:

        st.info("""
Sorry!

I don't know the answer yet.

In Class 11, we will connect this assistant to Google Gemini AI to answer almost any question.
""")

st.markdown("---")

st.subheader(" Try These Questions")

st.write("• What is Python?")

st.write("• What is Streamlit?")

st.write("• What is Machine Learning?")

st.write("• What is RAG?")

st.write("• What is Kyma AI?")