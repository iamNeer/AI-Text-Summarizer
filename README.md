# AI Text Summarizer
Summarizes text using Gemini, FastAPI and Streamlit.

## Run
1. pip install -r requirements.txt
2. Add GEMINI_API_KEY and GEMINI_MODEL to a .env file
3. uvicorn backend.main:app --reload
4. streamlit run frontend/app.py