import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
from pathlib import Path

load_dotenv(Path(__file__).resolve().parents[2] / "gapiKey.env")
# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Create Gemini client
client = genai.Client(api_key=api_key)


# Function to generate AI responses
def generate_response(prompt):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text