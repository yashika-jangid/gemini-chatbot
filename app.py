import streamlit as st
from google import genai

client = genai.Client()

st.set_page_config(page_title="Gemini Q&A App")
st.title("Ask Gemini")

user_query = st.text_input("Enter your question:")

if st.button("Submit"):
    if user_query:
        with st.spinner("Generating response..."):
            response = client.models.generate_content(
                model="gemini-4-hydrogen",
                contents=user_query,
            )
            st.write(response.text)
    else:
        st.warning("Please enter a question first.")
