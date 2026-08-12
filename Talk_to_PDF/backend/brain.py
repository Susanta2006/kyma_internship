import io
import pypdf
from google import genai
from google.genai import types


class PDFProcessor:
    @staticmethod
    def extract_text_with_pages(pdf_file) -> list[dict]:
        """
        Extracts text from an uploaded PDF file stream on a per-page basis.
        Returns a list of dicts containing page numbers and extracted text.
        """
        pdf_bytes = pdf_file.read()
        reader = pypdf.PdfReader(io.BytesIO(pdf_bytes))
        pages_data = []

        for idx, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            if text.strip():
                pages_data.append({
                    "page": idx + 1,
                    "text": text.strip()
                })

        return pages_data

    @staticmethod
    def build_full_context(pages_data: list[dict]) -> str:
        """
        Combines extracted page texts with explicit page markers for precise citation retrieval.
        """
        formatted_chunks = []
        for item in pages_data:
            formatted_chunks.append(f"--- [PAGE {item['page']}] ---\n{item['text']}")
        return "\n\n".join(formatted_chunks)


class GeminiBrain:
    SYSTEM_INSTRUCTION = """You are 'Talk to My Book', an expert AI reading assistant created for Kyma AI.
Your sole job is to help users understand and query the contents of their uploaded document.

STRICT ANSWERING RULES:
1. Grounding: Answer questions strictly using the provided Document Context. Do not bring in unverified external knowledge.
2. Page Citation: Whenever you cite facts, mention the specific page number in brackets (e.g., [PAGE 3]).
3. Accuracy: If the information requested is not present in the document, respond with:
   "Based on the uploaded document, I could not find information regarding this."
4. Formatting: Keep responses well-structured using clear bullet points and bold headers where appropriate.
5. Tone: Helpful, precise, academic, and professional.
"""

    def __init__(self, api_key: str, model_name: str = "gemini-3.6-flash"):
        """
        Initializes the GenAI Client using google-genai SDK.
        """
        if not api_key:
            raise ValueError("API Key is missing. Please set your GEMINI_API_KEY.")
        self.client = genai.Client(api_key=api_key)
        self.model_name = model_name

    def generate_document_summary(self, document_context: str) -> str:
        """
        Generates a structured executive summary of the document context.
        """
        prompt = f"""Analyze the provided document context and give a concise summary covering:
1. Main Objective / Core Theme
2. Key Topics Covered
3. Critical Insights or Takeaways

Document Context:
{document_context[:15000]}
"""
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=self.SYSTEM_INSTRUCTION,
                    temperature=0.2,
                )
            )
            return response.text if response.text else "Summary unavailable for this document."
        except Exception as e:
            return f"Error generating summary: {str(e)}"

    def chat_stream(self, query: str, document_context: str, chat_history: list[dict], temperature: float = 0.2):
        """
        Streams answer tokens from Gemini based on document context and conversational context using google-genai.
        """
        history_str = ""
        if chat_history:
            history_lines = []
            for msg in chat_history[-6:]:
                role_label = "User" if msg["role"] == "user" else "Assistant"
                history_lines.append(f"{role_label}: {msg['content']}")
            history_str = "\n".join(history_lines)

        full_prompt = f"""--- DOCUMENT CONTEXT ---
{document_context}

--- CONVERSATION HISTORY ---
{history_str}

--- CURRENT USER QUESTION ---
User: {query}

Answer using ONLY the provided document context:"""

        response = self.client.models.generate_content_stream(
            model=self.model_name,
            contents=full_prompt,
            config=types.GenerateContentConfig(
                system_instruction=self.SYSTEM_INSTRUCTION,
                temperature=temperature,
            )
        )

        for chunk in response:
            if chunk.text:
                yield chunk.text