import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/summarize"

st.set_page_config(page_title="AI Text Summarizer", page_icon="📝")
st.title("📝 AI Text Summarizer")
st.write("Paste text below and get a concise summary.")

text = st.text_area("Your text", height=250)

col1, col2 = st.columns(2)
style = col1.selectbox("Style", ["bullets", "one sentence", "short paragraph"])
max_words = col2.slider("Max words", 10, 300, 100)

if st.button("Summarize"):
    if len(text.strip()) < 20:
        st.warning("Please enter at least 20 characters.")
    else:
        with st.spinner("Summarizing..."):
            try:
                resp = requests.post(
                    API_URL,
                    json={"text": text, "style": style, "max_words": max_words},
                    timeout=60,
                )
                if resp.status_code == 200:
                    st.subheader("Summary")
                    st.write(resp.json()["summary"])
                else:
                    st.error(f"API error {resp.status_code}: {resp.text}")
            except requests.exceptions.RequestException:
                st.error("Could not reach the API. Is the FastAPI server running?")