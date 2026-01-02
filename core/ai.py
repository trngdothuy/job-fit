import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def send_to_ai(prompt: str) -> str:
    # print("DEBUG PROMPT SENT TO AI:\n", prompt)
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()


