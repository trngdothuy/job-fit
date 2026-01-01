import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def send_to_ai(prompt: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Hello!"}
        ]
    )
    return response.choices[0].message.content.strip()


