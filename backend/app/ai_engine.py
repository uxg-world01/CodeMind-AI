import ollama

from .config import MODEL, OLLAMA_HOST
from .prompts import SYSTEM_PROMPT

client = ollama.Client(host=OLLAMA_HOST)


def generate_response(message: str, history=None):
    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    if history:
        messages.extend(history[-12:])

    messages.append({
        "role": "user",
        "content": message
    })

    response = client.chat(
        model=MODEL,
        messages=messages,
        options={
            "temperature": 0.2,
            "num_ctx": 8192
        }
    )

    return response["message"]["content"]