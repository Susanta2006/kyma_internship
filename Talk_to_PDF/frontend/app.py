import os
import sys
import streamlit as st
from dotenv import load_dotenv

# Ensure parent directory is in path for backend imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from backend.brain import PDFProcessor, GeminiBrain
except ImportError:
    st.error("Could not import backend modules. Verify that `backend/brain.py` exists.")

load_dotenv()

st.set_page_config(
    page_title="Talk to My Book | Kyma AI",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        background-color: #0b0f19;
        color: #e2e8f0;
    }
    .header-card {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #334155;
        padding: 20px 24px;
        border-radius: 12px;
        margin-bottom: 20px;
    }
    .title-text {
        color: #38bdf8;
        font-size: 2rem;
        font-weight: 700;
        margin: 0;
    }
    .sub-text {
        color: #94a3b8;
        font-size: 0.95rem;
        margin-top: 4px;
    }
    .team-badge {
        background: #1e293b;
        border: 1px solid #3b82f6;
        color: #93c5fd;
        padding: 10px;
        border-radius: 8px;
        font-size: 0.85rem;
        line-height: 1.5;
    }
</style>
""", unsafe_allow_html=True)


def init_session():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "pdf_processed" not in st.session_state:
        st.session_state.pdf_processed = False
    if "document_context" not in st.session_state:
        st.session_state.document_context = ""
    if "pages_data" not in st.session_state:
        st.session_state.pages_data = []
    if "doc_summary" not in st.session_state:
        st.session_state.doc_summary = ""
    if "doc_name" not in st.session_state:
        st.session_state.doc_name = ""


def render_sidebar():
    with st.sidebar:
        st.title("⚙️ Control Panel")
        
        api_key = os.getenv("GEMINI_API_KEY", "")

        model_name = st.selectbox(
            "Model Engine",
            options=["gemini-3.6-flash", "gemini-2.0-flash-exp","gemini-2.5-flash-lite"],
            index=0
        )

        temperature = st.slider(
            "Temperature (Strictness)",
            min_value=0.0,
            max_value=1.0,
            value=0.2,
            step=0.05,
            help="Lower values produce strictly document-bound answers."
        )

        st.divider()

        if st.button("🧹 Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        if st.button("🔄 Reset PDF", use_container_width=True):
            st.session_state.messages = []
            st.session_state.pdf_processed = False
            st.session_state.document_context = ""
            st.session_state.pages_data = []
            st.session_state.doc_summary = ""
            st.session_state.doc_name = ""
            st.rerun()

        st.divider()

        st.markdown("### 🏢 Internship Project")
        st.markdown("**Company:** Kyma AI Innovations")
        st.markdown("""
        <div class="team-badge">
        <strong>Team Members:</strong><br/>
        • Susanta Banik<br/>
        • Pratik Debnath<br/>
        • Sarmistha Malla<br/>
        • Rupasri
        </div>
        """, unsafe_allow_html=True)

    return api_key, model_name, temperature


def main():
    init_session()
    api_key, model_name, temperature = render_sidebar()

    st.markdown("""
    <div class="header-card">
        <div class="title-text">📖 Talk to My Book</div>
        <div class="sub-text">Upload any PDF document, generate instant summaries, and ask grounded questions powered by Google Gemini.</div>
    </div>
    """, unsafe_allow_html=True)

    # File uploader section
    if not st.session_state.pdf_processed:
        uploaded_file = st.file_uploader("Upload a PDF to get started", type=["pdf"])

        if uploaded_file is not None:
            if not api_key:
                st.error("Please provide a Gemini API Key in the sidebar or `.env` file.")
            else:
                with st.spinner("Parsing document text and generating summary..."):
                    try:
                        pages_data = PDFProcessor.extract_text_with_pages(uploaded_file)
                        if pages_data:
                            full_context = PDFProcessor.build_full_context(pages_data)
                            st.session_state.pages_data = pages_data
                            st.session_state.document_context = full_context
                            st.session_state.doc_name = uploaded_file.name
                            st.session_state.pdf_processed = True

                            try:
                                brain = GeminiBrain(api_key=api_key, model_name=model_name)
                                summary = brain.generate_document_summary(full_context)
                                st.session_state.doc_summary = summary
                            except Exception as sum_err:
                                st.session_state.doc_summary = f"Loaded {len(pages_data)} pages successfully."

                            st.rerun()
                        else:
                            st.error("Unable to extract text. Ensure the PDF contains readable text (not scanned images).")
                    except Exception as e:
                        st.error(f"Error processing PDF: {str(e)}")

    # Active Document view & Streaming chat
    if st.session_state.pdf_processed:
        col1, col2 = st.columns([4, 1])
        with col1:
            st.info(f"📄 **Active Document:** {st.session_state.doc_name} ({len(st.session_state.pages_data)} pages parsed)")
        with col2:
            if st.button("Change PDF"):
                st.session_state.pdf_processed = False
                st.rerun()

        if st.session_state.doc_summary:
            with st.expander("✨ Document Overview & Key Takeaways", expanded=True):
                st.markdown(st.session_state.doc_summary)

        st.divider()

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        user_query = st.chat_input("Ask anything about this document...")

        if user_query:
            if not api_key:
                st.error("Please supply a Gemini API Key to chat.")
                st.stop()

            st.session_state.messages.append({"role": "user", "content": user_query})
            with st.chat_message("user"):
                st.markdown(user_query)

            with st.chat_message("assistant"):
                placeholder = st.empty()
                full_response = ""

                try:
                    brain = GeminiBrain(api_key=api_key, model_name=model_name)
                    stream = brain.chat_stream(
                        query=user_query,
                        document_context=st.session_state.document_context,
                        chat_history=st.session_state.messages[:-1],
                        temperature=temperature
                    )

                    for chunk in stream:
                        full_response += chunk
                        placeholder.markdown(full_response + "▌")

                    placeholder.markdown(full_response)
                except Exception as e:
                    full_response = f"⚠️ Error generating response: {str(e)}"
                    placeholder.markdown(full_response)

            st.session_state.messages.append({"role": "assistant", "content": full_response})


if __name__ == "__main__":
    main()