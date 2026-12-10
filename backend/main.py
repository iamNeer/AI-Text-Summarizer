from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend.summarizer import summarize,summarize_long

app = FastAPI(title="AI Text Summarizer")


class SummarizeRequest(BaseModel):
    text: str = Field(..., min_length=20, max_length=20000)
    style: str = "bullets"
    max_words: int = Field(100, ge=10, le=500)


class SummarizeResponse(BaseModel):
    summary: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/summarize", response_model=SummarizeResponse)
def summarize_endpoint(req: SummarizeRequest):
    try:
        result = summarize_long(req.text, req.style, req.max_words)
    except Exception:
        raise HTTPException(status_code=502, detail="The AI service failed. Try again.")
    return SummarizeResponse(summary=result)