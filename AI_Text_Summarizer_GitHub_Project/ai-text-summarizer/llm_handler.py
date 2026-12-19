import os
import requests


def generate_summary(text, instruction):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not configured. Copy .env.example to .env and add your API key."
        )

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    endpoint = "https://api.openai.com/v1/chat/completions"
    payload = {
        "model": model,
        "temperature": 0.2,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a careful text-summarization assistant. "
                    "Use only information present in the user's source text. "
                    "Never invent facts, names, numbers, or conclusions. "
                    "If something is unclear in the source, do not guess."
                )
            },
            {
                "role": "user",
                "content": f"{instruction}\n\nSOURCE TEXT:\n{text}"
            }
        ]
    }
    try:
        response = requests.post(
            endpoint,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=payload,
            timeout=90
        )
        if response.status_code >= 400:
            try:
                detail = response.json().get("error", {}).get("message", "The AI provider returned an error.")
            except ValueError:
                detail = "The AI provider returned an error."
            raise RuntimeError(f"AI API error: {detail}")
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()
    except requests.Timeout:
        raise RuntimeError("The AI service took too long to respond. Please try again.")
    except requests.RequestException:
        raise RuntimeError("Could not connect to the AI service. Check your internet connection.")
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("The AI service returned an unexpected response.")
