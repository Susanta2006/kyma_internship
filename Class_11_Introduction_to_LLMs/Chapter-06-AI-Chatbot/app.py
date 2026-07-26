import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API Key
load_dotenv()

# Create Client
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

print("=" * 50)
print(" Kyma AI Chatbot")
print("=" * 50)
print("Type 'exit' to quit.\n")

while True:

    question = input("You : ")

    if question.lower() == "exit":
        print("\nThank you for using Kyma AI Chatbot.")
        break

    response = client.models.generate_content(

        model="gemini-2.5-flash",

        contents=question,

        config=types.GenerateContentConfig(

            system_instruction="""
            You are an AI Trainer from Kyma AI Innovations.

            Explain everything in simple English.

            Give practical examples.

            Keep answers beginner friendly.
            """,

            temperature=0.5
        )
    )

    print("\nGemini :\n")
    print(response.text)
    print("\n" + "-" * 60 + "\n")