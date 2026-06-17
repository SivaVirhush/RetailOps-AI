from openai import OpenAI

from app.core.config import get_settings


def complete(system: str, user: str, fallback: str) -> str:
    settings = get_settings()
    if not settings.openai_api_key:
        return fallback
    client = OpenAI(api_key=settings.openai_api_key)
    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content or fallback
