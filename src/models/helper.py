from ollama import Client

from src.config.config import (
    OLLAMA_API_KEY,
    OLLAMA_HOST,
    OLLAMA_MODEL,
)


def create_ollama_client() -> Client:
    """
    Creates a client connected directly to Ollama Cloud.
    """

    if not OLLAMA_API_KEY:
        raise RuntimeError(
            "OLLAMA_API_KEY was not configured."
        )

    return Client(
        host=OLLAMA_HOST,
        headers={
            "Authorization": f"Bearer {OLLAMA_API_KEY}"
        },
    )


def chat_with_model(
    messages: list[dict],
) -> str:
    """
    Sends messages to the configured Ollama Cloud model.
    """

    client = create_ollama_client()

    response = client.chat(
        model=OLLAMA_MODEL,
        messages=messages,
    )

    return response["message"]["content"]


messages = [
    {
        "role": "user",
        "content": "Olá, pode me ajudar com uma vaga de emprego?"
    }
]

response = chat_with_model(messages=messages)
print(response)