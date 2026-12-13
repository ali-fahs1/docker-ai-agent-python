import os
from langchain_google_genai import ChatGoogleGenerativeAI

GEMINI_MODEL_NAME = os.environ.get('GEMINI_MODEL_NAME') or 'gemini-2.5-flash'
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise NotImplementedError("`GEMINI_API_KEY` is required")


def get_gemini_llm():
    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL_NAME,
        google_api_key=GEMINI_API_KEY,
    )
