import requests
from Helpers.config import GEMINI_API_KEY
from google import genai

client = genai.Client(api_key=GEMINI_API_KEY)


def ask_gemini(prompt: str) -> str:
    response = client.models.generate_content(
    model="gemini-2.5-pro", contents= prompt
    )
    
    return response.text