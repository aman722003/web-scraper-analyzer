import pandas as pd
# read csv
df = pd.read_csv("data/raw/quotes.csv")

# show first 5 rows
print(df.head())

# dataset information
print(df.info())

# total quotes
print("Total quotes:",len(df))

# unique authors
print("unique authors:",df["Author"].nunique())

# most frequent authors
print(df["Author"].value_counts().head(10))

# create quote length column
df["Quote_length"] = df["Quote"].apply(len)

# Average quote length
print("Average Quote Length:", df["Quote_length"].mean())
