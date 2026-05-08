import pandas as pd
import matplotlib.pyplot as plt

# read dataset
df = pd.read_csv("data/raw/quotes.csv")

# top_authors Bar Chart
top_authors = df["Author"].value_counts().head(10)
plt.figure(figsize=(10,5))
top_authors.plot(kind="bar")
plt.title("Top 10 Authors")
plt.xlabel("Authors")
plt.ylabel("Number of Quotes")
plt.xticks(rotation=45)
plt.savefig("visualizations/top_authors.png")
plt.show()

# Quote length Histogram
df["Quote_Length"] = df["Quote"].apply(len)
plt.figure(figsize=(10, 5))
plt.hist(df["Quote_Length"], bins=20)
plt.title("Quote Length Distribution")
plt.xlabel("Quote Length")
plt.ylabel("Frequency")

plt.savefig("visualizations/quote_length_distribution.png")

plt.show()