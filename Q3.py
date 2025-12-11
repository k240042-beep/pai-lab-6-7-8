import pandas as pd
import matplotlib.pyplot as plt

# Load your CSV file
df = pd.read_csv("Mobile Reviews Sentiment.csv")   # change file name if needed

# Count how many of each sentiment
sentiment_counts = df['Sentiment'].value_counts()

# Pie chart
plt.figure(figsize=(6,6))
plt.pie(sentiment_counts, labels=sentiment_counts.index, autopct='%1.1f%%')
plt.title("Sentiment Distribution (Positive, Negative, Neutral)")
plt.show()
