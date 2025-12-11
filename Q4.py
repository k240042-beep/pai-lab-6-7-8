import pandas as pd
import matplotlib.pyplot as plt

# Load your CSV file
df = pd.read_csv("Mobile Reviews Sentiment.csv")   # change file name if needed

# Compute overall means
mean_price = df['Price'].mean()
mean_rating = df['Rating'].mean()

# Identify overpriced models
df['Overpriced'] = (df['Price'] > mean_price) & (df['Rating'] < mean_rating)

# Plot scatter
plt.figure(figsize=(8,6))
plt.scatter(df['Price'], df['Rating'], label="Normal Models")

# Highlight overpriced models
overpriced_df = df[df['Overpriced']]
plt.scatter(overpriced_df['Price'], overpriced_df['Rating'],
            s=80, edgecolor='red', facecolor='none', label="Overpriced Models")

# Mean reference lines
plt.axvline(mean_price, color='gray', linestyle='--', label="Mean Price")
plt.axhline(mean_rating, color='gray', linestyle='--', label="Mean Rating")

plt.xlabel("Price")
plt.ylabel("Rating")
plt.title("Overpriced Models (High Price, Low Rating)")
plt.legend()
plt.show()
