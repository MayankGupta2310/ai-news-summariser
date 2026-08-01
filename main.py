import requests
from groq import Groq
import streamlit as st

NEWS_KEY = st.secrets["NEWS_KEY"]
GROQ_KEY = st.secrets["GROQ_KEY"]
st.title("AI News Summarizer")
st.write("Top headlines summarized by AI")

if st.button("Fetch & Summarize News"):
                        with st.spinner("Fetching news..."):
                            response = requests.get(
                                "https://newsapi.org/v2/top-headlines",
                                params={"country": "us", "apiKey": NEWS_KEY}
                            )
                            articles = response.json()["articles"]
                            client = Groq(api_key=GROQ_KEY)

                        for article in articles[:5]:
                            title = article["title"]
                            description = article["description"]

                            if description:
                                with st.spinner(f"Summarizing..."):
                                    chat = client.chat.completions.create(
                                        model="llama-3.3-70b-versatile",
                                        messages=[{"role": "user", "content": f"Summarize in one sentence: {description}"}]
                                    )
                                    summary = chat.choices[0].message.content

                                st.subheader(title)
                                st.write(summary)
                                st.divider()