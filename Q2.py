import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('/mnt/data/Mobile Reviews Sentiment.csv')

# Calculate average price for each brand
avg_price = df.groupby('brand')['price_usd'].mean().sort_values()

# Plot chart
plt.figure(figsize=(10,6))
plt.bar(avg_price.index, avg_price.values)
plt.xlabel("Brand")
plt.ylabel("Average Price (USD)")
plt.title("Average Price by Mobile Brand (USD)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Print average price values
avg_price
