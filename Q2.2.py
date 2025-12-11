import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('/mnt/data/Mobile Reviews Sentiment.csv')

# Plot histogram of ratings
plt.figure(figsize=(8,6))
plt.hist(df['rating'].dropna(), bins=10)
plt.xlabel("Rating")
plt.ylabel("Number of Reviews")
plt.title("Distribution of Ratings Across All Reviews")
plt.tight_layout()
plt.show()
