import streamlit as st
import requests

st.title("Sentiment Analyzer (Mistral)")

text_input = st.text_area("Enter your sentence here:")

if st.button("Analyze"):
    res = requests.post("http://localhost:8000/analyze/", data={"text": text_input})
    if res.status_code == 200:
        sentiment = res.json().get("sentiment", "No sentiment returned.")
    else:
        sentiment = f"Error: {res.status_code} - {res.text}"

    st.subheader("Predicted Sentiment:")
    st.write(sentiment)
