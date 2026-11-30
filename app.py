import streamlit as st
from google import genai
from google.genai.errors import APIError

client = genai.Client()

st.set_page_config(page_title="Gemini Q&A App")
st.title("Ask Gemini")

user_query = st.text_input("Enter your question:")

if st.button("Submit"):
    if user_query:
        with st.spinner("Generating response..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=user_query,
                )
                st.write(response.text)
            except APIError as e:
                st.error(f"Gemini API Error ({e.code}): {e.message}")
    else:
        st.warning("Please enter a question first.")
