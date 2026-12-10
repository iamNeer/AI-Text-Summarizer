import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def summarize(text: str, style: str = "bullets", max_words: int = 100) -> str:
    prompt = (
        f"Summarize the text below as {style} in at most {max_words} words. "
        f"Use only information from the text.\n\nTEXT:\n{text}"
    )
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text