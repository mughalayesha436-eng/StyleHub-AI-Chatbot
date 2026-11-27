
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API keys from the .env file
load_dotenv()

# Get the Groq API key
api_key = os.getenv("GROQ_API_KEY")

# Check whether the API key exists
if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Connect to Groq
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# Create a function to get AI responses
def get_groq_response(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI shopping assistant for StyleHub, an online clothing store."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


# Test the Groq connection
if __name__ == "__main__":
    answer = get_groq_response("Hello! Introduce yourself as StyleHub's shopping assistant.")
    print(answer)
