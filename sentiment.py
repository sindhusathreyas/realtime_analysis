import tweepy
from textblob import TextBlob
import pandas as pd
import datetime

# Twitter API credentials (replace with your actual keys)
bearer_token = "AAAAAAAAAAAAAAAAAAAAAGKc1wEAAAAAV0RAZplb8Hb8yUVIkjCOgvj1dvo%3DJu80LBEzn3R1pR9qwPJqYNVtPktfzdPG32Ybw3UiClMO1oGNQk"

# Tweepy client (v2)
client = tweepy.Client(bearer_token=bearer_token)

# Store analyzed tweets
tweets_data = []

# Fetch tweets in real time (limited to recent for free access)
response = client.search_recent_tweets(query=keyword, max_results=10, tweet_fields=['created_at','text'])

for tweet in response.data:
    text = tweet.text
    time = tweet.created_at

    # Sentiment analysis
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity

    sentiment_label = 'Positive' if sentiment > 0 else 'Negative' if sentiment < 0 else 'Neutral'
    
    tweets_data.append({
        'Time': time,
        'Tweet': text,
        'Sentiment': sentiment_label
    })

# Convert to DataFrame
df = pd.DataFrame(tweets_data)
print(df)