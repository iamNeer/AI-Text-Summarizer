import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def chunk_text(text: str, max_chars: int = 4000) -> list[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []
    current = ""

    for para in paragraphs:
        # a single paragraph longer than max_chars gets cut into pieces
        while len(para) > max_chars:
            if current:
                chunks.append(current)
                current = ""
            chunks.append(para[:max_chars])
            para = para[max_chars:]

        if not current:
            current = para
        elif len(current) + 2 + len(para) <= max_chars:
            current += "\n\n" + para
        else:
            chunks.append(current)
            current = para

    if current:
        chunks.append(current)
    return chunks

def summarize(text: str, style: str = "bullets", max_words: int = 100) -> str:
    prompt = (
        f"Summarize the text below as {style} in at most {max_words} words. "
        f"Use only information from the text.\n\nTEXT:\n{text}"
    )
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text

def summarize_long(text: str, style: str = "bullets", max_words: int = 100,
                   chunk_size: int = 4000) -> str:
    chunks = chunk_text(text, chunk_size)
    print(f"Chunks: {len(chunks)}")

    if len(chunks) == 1:
        return summarize(text, style, max_words)

    # MAP: summarize each chunk
    partials = [summarize(c, "bullets", 80) for c in chunks]

    # REDUCE: summarize the summaries
    combined = "\n\n".join(partials)
    return summarize(combined, style, max_words)