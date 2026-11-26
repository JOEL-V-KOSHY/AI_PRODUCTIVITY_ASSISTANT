
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Testing Gemini 3.5 Flash...")

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="Explain Machine Learning in 3 simple sentences."
    )

    print("\nAI RESPONSE:")
    print(response.text)

    print("\nSUCCESS! Gemini API is working.")

except Exception as e:
    print("\nERROR:")
    print(e)
