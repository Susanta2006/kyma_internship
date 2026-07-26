import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

response = client.models.generate_content(
    model="gemini-2.5-flash",

    contents="Suggest a company name for an AI startup.",

    config=types.GenerateContentConfig(
        temperature=0.0
    )
)

print(response.text)