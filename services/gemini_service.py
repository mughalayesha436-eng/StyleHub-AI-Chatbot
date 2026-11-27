
import os
from dotenv import load_dotenv
from google import genai

# Load API keys
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Check API key
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=api_key)


# Create a function for Gemini responses
def get_gemini_response(prompt):

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text


# Test Gemini connection
if __name__ == "__main__":
    answer = get_gemini_response(
        "Hello! Introduce yourself as StyleHub's shopping assistant."
    )

    print(answer)
