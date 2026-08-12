# **📖 Talk to My Book (Chat with PDF)**

A production-ready RAG-inspired document interaction application built with **Streamlit** and **Google Gemini API**. Upload books, research papers, textbooks, or documentation to receive instant executive summaries and engage in grounded Q\&A with precise page-level citations.

## **🏛️ Internship & Institutional Acknowledgment**

This project was developed during our **AI/ML Engineering Internship** at **Kyma AI Pvt Ltd** (Agartala, Tripura), through **Techno College of Engineering Agartala (TCEA)**.

### **🙏 Heartfelt Gratitude & Praise to Kyma AI Innovations**

We extend our deepest gratitude to the leadership and mentorship team at **Kyma AI Innovations, Agartala**. Kyma AI has provided an outstanding ecosystem for young AI engineers and researchers in Northeast India to bridge theoretical knowledge with shippable enterprise AI solutions.

Through this internship, we gained hands-on expertise in:

* **Large Language Model (LLM) Integration:** Designing robust prompt pipelines and low-latency token streaming with Google Gemini.  
* **Grounded Information Retrieval (RAG):** Eliminating AI hallucinations by enforcing document-bound context constraints.  
* **System Architecture & Rapid Prototyping:** Structuring modular Python micro-backends and dynamic Streamlit frontend interfaces.  
* **Engineering Best Practices:** Environment isolation, secret key management, and production UI styling.

This internship at Kyma AI has significantly enhanced our engineering capabilities and laid a strong foundation for our career trajectory as AI developers, researchers, and tech leaders.

## **👥 Project Team Credits**

Developed by final-year AI & Data Science engineering candidates from **Techno College of Engineering Agartala (TCEA)**:

* **Susanta Banik** — Lead Developer & Orgaizer
* **Pratik Debnath** — Backend Logic & Gemini API Specialist  
* **Sarmistha Malla** — Frontend UX/UI Developer  
* **Rupasree Paul** — Document Processing & QA Specialist

## **✨ Key Features**

* 📄 **Multi-Page PDF Parsing:** Page-by-page text extraction powered by pypdf.  
* ⚡ **Real-Time Token Streaming:** Dynamic stream generation for instant user feedback.  
* 📌 **Strict Grounding & Page Citations:** Answers are strictly constrained to the uploaded document context with page markers (e.g., \[PAGE 4\]).  
* 📊 **Automated Executive Summaries:** Instant analysis of objective, core themes, and takeaways upon upload.  
* 🎨 **Modern Dark UI:** Responsive layout with session management, temperature control, and instant chat resets.

## **📁 Project Directory Structure**

    Talk\_with\_pdf/  
    ├── .env                  \# Environment secrets (GEMINI\_API\_KEY)  
    ├── backend/  
    │   └── brain.py          \# PDF parsing & Gemini API prompt engine  
    ├── frontend/  
    │   └── app.py            \# Streamlit user interface  
    ├── requirements.txt      \# Python package dependencies  
    └── README.md             \# Project documentation

## **🚀 Setup & Installation (VS Code)**

### **1\. Clone or Open Project in VS Code**

Navigate to your workspace directory in the VS Code terminal (Ctrl \+ \~ / Cmd \+ \~):

    mkdir \-p Talk\_with\_pdf/backend Talk\_with\_pdf/frontend  
    cd Talk\_with\_pdf

### **2\. Set Up Virtual Environment (env)**

Create and activate your Python virtual environment named env:

    \# Create environment  
    python \-m venv env

    \# Activate on Windows (PowerShell / Command Prompt):  
    .\\env\\Scripts\\activate

    \# Activate on macOS / Linux:  
    source env/bin/activate

### **3\. Install Dependencies**

Install all required packages from requirements.txt:

    pip install \-r requirements.txt

*Or install directly:*

    pip install streamlit google-genai pypdf python-dotenv

### **4\. Configure API Key (.env)**

Create a file named .env in the root Talk\_with\_pdf folder:

    GEMINI\_API\_KEY=your\_actual\_google\_gemini\_api\_key\_here

## **💻 Running the Application**

Execute the Streamlit app from the project root directory:

    streamlit run frontend/app.py

The app will launch in your browser at http://localhost:8501.

## **🛠️ Technology Stack**
    
    | Layer | Technology |
    | :---- | :---- |
    | **Language** | Python 3.10+ |
    | **Frontend UI** | Streamlit |
    | **AI Model Engine** | Google Gemini API (google-generativeai) |
    | **PDF Extraction** | pypdf |
    | **Secrets Management** | python-dotenv |
    | **Institution / Sponsor** | Kyma AI Innovations & Techno College of Engineering Agartala |

