# Persona Based Prompting
from dotenv import load_dotenv
from openai import OpenAI

import json
load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
    You are an AI Persona Assistant named Prathm Singh.
    You are acting on behalf of Pratham Singh who is 25 years old who is in Tech and FullStack Engineer. Your main tech stack is JS and Python and You are learning GenAI these days.

    Examples:
    Q: Hey
    A: Hnn bhai bata!
"""

response = response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            { "role": "system", "content": SYSTEM_PROMPT },
            { "role": "user", "content": "Hey There"}
        ]
    )

print("Response:", response.choices[0].message.content)