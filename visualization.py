

import pandas as pd

df = pd.read_csv(r"books_dataset.csv")

print(df.head())

import matplotlib.pyplot as plt

# Convert price column to numeric

df["Price"] = df["Price"].str.replace("£", "", regex=False)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Select first 10 books

books = df.head(10)

# Create bar chart

plt.figure(figsize=(12, 6))

plt.bar(books["Book Title"], books["Price"])

plt.title("Price of First 10 Books")

plt.xlabel("Book Title")

plt.ylabel("Price (£)")

plt.xticks(rotation=90)

plt.tight_layout()

plt.show()
import matplotlib.pyplot as plt

# Convert Price into numeric values

df["Price"] = pd.to_numeric(

    df["Price"].astype(str).str.replace("£", "", regex=False),

    errors="coerce"

)

# Create histogram

plt.figure(figsize=(10, 5))

plt.hist(df["Price"].dropna(), bins=10)
import os

output_folder = os.path.join(os.getcwd(), "visualizations")

os.makedirs(output_folder, exist_ok=True)

print("Chart folder:", output_folder)
plt.savefig(


    os.path.join(output_folder, "rating_chart.png"),

    dpi=300,

    bbox_inches="tight"

)

plt.show()

plt.close()
plt.savefig("visualizations/price_distribution.png", dpi=300)

plt.savefig("visualizations/availability_chart,\.png",dpi=300)
plt.savefig("visualizations/top_10_books.png", dpi=300)
plt.savefig("visualizations/rating_chart.png", dpi=300)



plt.title("Distribution of Book Prices")

plt.xlabel("Book Price (£)")

plt.ylabel("Number of Books")

plt.show()
import seaborn as sns

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Rating")

plt.title("Number of Books by Rating")

plt.xlabel("Book Rating")

plt.ylabel("Number of Books")

plt.show()
import seaborn as sns

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Rating")

plt.title("Number of Books by Rating")

plt.xlabel("Book Rating")

plt.ylabel("Number of Books")

plt.show()
import matplotlib.pyplot as plt

import seaborn as sns

top_books = df.nlargest(10, "Price")

plt.figure(figsize=(12, 6))

sns.barplot(data=top_books, x="Price", y="Title")

plt.title("Top 10 Most Expensive Books")

plt.xlabel("Price (£)")

plt.ylabel("Book Title")

plt.tight_layout()

plt.show()
import os

os.makedirs("visualizations", exist_ok=True)

# 1. Price distribution

plt.figure(figsize=(10, 5))

plt.hist(df["Price"].dropna(), bins=10)

plt.title("Price Distribution")

plt.savefig("visualizations/price_distribution.png", dpi=300)

plt.show()

plt.close()

# 2. Rating chart

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Rating")

plt.title("Book Ratings")

plt.savefig("visualizations/rating_chart.png", dpi=300)

plt.show()

plt.close()

# 3. Availability chart

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Available")

plt.title("Book Availability")

plt.savefig("visualizations/availability_chart.png", dpi=300)

plt.show()

plt.close()

# 4. Top 10 expensive books

top_books = df.nlargest(10, "Price")

plt.figure(figsize=(12, 6))

sns.barplot(data=top_books, x="Price", y="Title")

plt.title("Top 10 Expensive Books")

plt.tight_layout()

plt.savefig("visualizations/top_10_books.png", dpi=300)

plt.show()

plt.close()
# Correlation Heatmap

numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(8, 6))

sns.heatmap(

    numeric_df.corr(),

    annot=True,

    cmap="coolwarm"

)

plt.title("Book Dataset Correlation Heatmap")

plt.savefig(

    "visualizations/correlation_heatmap.png",

    dpi=300,

    bbox_inches="tight"

)

plt.show()

plt.close()
print(df.dtypes)

print(df.select_dtypes(include="number").columns)



print(df.columns.tolist())

print(df.shape)

print(df.head(2))
