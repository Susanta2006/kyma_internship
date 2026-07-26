import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load Environment Variables
load_dotenv()

# Create Gemini Client
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

print("=" * 60)
print("🎓 Welcome to Kyma AI Study Assistant")
print("=" * 60)
print("Ask any study-related question.")
print("Type 'exit' to quit.\n")

while True:

    question = input(" You : ")

    if question.lower() == "exit":
        print("\n Thank you for using Kyma AI Study Assistant.")
        break

    try:

        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=question,

            config=types.GenerateContentConfig(

                system_instruction="""
                You are an expert AI Trainer from Kyma AI Innovations.

                Explain every topic in very simple English.

                Follow this format:

                1. Definition

                2. Easy Explanation

                3. Real-life Example

                4. Key Points

                5. Summary

                Keep answers beginner friendly.
                """,

                temperature=0.4
            )
        )

        print("\n AI Study Assistant\n")

        print(response.text)

        print("\n" + "=" * 60 + "\n")

    except Exception as e:

        print("\n Error:", e)