from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

client = genai.Client(
    api_key=os.environ.get('GEMINI_API_KEY')
)

response = client.models.generate_content(
    model="gemini-4-hydrogen", contents="Explain how AI works in a few words"
)

print(response.text)