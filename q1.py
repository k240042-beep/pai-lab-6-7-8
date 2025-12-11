import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('/mnt/data/Mobile Reviews Sentiment.csv')

# Compute average overall rating for each brand
avg_rating = df.groupby('brand')['rating'].mean().sort_values()

# Plot the results
plt.figure(figsize=(12,6))
plt.bar(avg_rating.index, avg_rating.values)
plt.xlabel("Mobile Brand")
plt.ylabel("Average Overall Rating")
plt.title("Average Overall Rating per Mobile Brand")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
