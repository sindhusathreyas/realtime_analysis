import streamlit as st
import pandas as pd
from textblob import TextBlob
import tweepy

# Twitter API setup
client = tweepy.Client(bearer_token="AAAAAAAAAAAAAAAAAAAAAGKc1wEAAAAAV0RAZplb8Hb8yUVIkjCOgvj1dvo%3DJu80LBEzn3R1pR9qwPJqYNVtPktfzdPG32Ybw3UiClMO1oGNQk")

st.title("🔍 Real-Time Twitter Sentiment Analyzer")
query = st.text_input("Enter a topic to search tweets:")

if query:
    import time
    try:
        response = client.search_recent_tweets(query=query, max_results=10, tweet_fields=['created_at','text'])
    except tweepy.TooManyRequests as e:
        st.error("❗ Rate limit reached. Please wait a few minutes and try again.")
        st.stop()
    except Exception as e:
        st.error(f"❗ An unexpected error occurred: {e}")
        st.stop()

    tweets = []

    if response.data:  
        for tweet in response.data:
            blob = TextBlob(tweet.text)
            sentiment = blob.sentiment.polarity
            label = 'Positive' if sentiment > 0 else 'Negative' if sentiment < 0 else 'Neutral'
            tweets.append({'Time': tweet.created_at, 'Tweet': tweet.text, 'Sentiment': label})

        df = pd.DataFrame(tweets)
        st.dataframe(df)

        st.bar_chart(df['Sentiment'].value_counts())
    else:
        st.info("No tweets found for this query.")