import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API Key
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

response = client.models.generate_content(
    model="gemini-2.5-flash",

    contents="Explain Python Programming.",

    config=types.GenerateContentConfig(

        system_instruction="""
        You are an experienced Python teacher.

        Explain every topic in simple English.

        Give examples.

        Keep answers beginner friendly.
        """
    )
)

print("\n===== Gemini Response =====\n")

print(response.text)

print("\n===========================\n")