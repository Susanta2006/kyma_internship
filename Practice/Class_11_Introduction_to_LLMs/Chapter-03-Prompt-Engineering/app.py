import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

bad_prompt = "Explain Python."

good_prompt = """
You are an experienced Python instructor.

Explain Python for absolute beginners.

Use simple language.

Provide:
1. Definition
2. Features
3. Real-life example
4. Advantages
5. Conclusion

Keep it under 250 words.
"""

print("===== Bad Prompt =====\n")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=bad_prompt
)

print(response.text)

print("\n" + "=" * 60 + "\n")

print("===== Good Prompt =====\n")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=good_prompt
)

print(response.text)