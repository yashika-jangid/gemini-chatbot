import streamlit as st
from google import genai
from google.genai import types
from google.genai.errors import APIError

# Set a 15-second timeout and disable slow background retries
client = genai.Client(
    http_options=types.HttpOptions(
        timeout=15_000,
        retry_options=types.HttpRetryOptions(attempts=1),
    )
)

st.set_page_config(page_title="Gemini Q&A App")
st.title("Ask Gemini")

user_query = st.text_input("Enter your question:")

if st.button("Submit"):
    if user_query:
        with st.spinner("Generating response..."):
            # Try the ultra-fast model first, then fall back if busy
            for model_name in ["gemini-3.5-flash-lite", "gemini-3.8-flash"]:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=user_query,
                    )
                    st.write(response.text)
                    break
                except APIError as e:
                    if model_name == "gemini-3.8-flash":
                        st.error(f"Gemini API Error ({e.code}): {e.message}")
    else:
        st.warning("Please enter a question first.")
