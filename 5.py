import pandas as pd
import matplotlib.pyplot as plt

# Load your CSV file
df = pd.read_csv("Mobile Reviews Sentiment.csv")   # change if needed

# Ensure Sentiment is treated as category
df['Sentiment'] = df['Sentiment'].astype('category')

# Box plot comparing ratings across sentiments
plt.figure(figsize=(8,6))
df.boxplot(column='Rating', by='Sentiment')

plt.title("Sentiment vs Rating Comparison")
plt.suptitle("")   # removes default extra title
plt.xlabel("Sentiment")
plt.ylabel("Rating")
plt.show()
