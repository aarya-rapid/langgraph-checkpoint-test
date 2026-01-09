import os
from langchain_openai import ChatOpenAI

def get_llm():
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY not set")

    return ChatOpenAI(
        # model="mistralai/mistral-7b-instruct:free",
        model="xiaomi/mimo-v2-flash:free",
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
        temperature=0.2,
    )
