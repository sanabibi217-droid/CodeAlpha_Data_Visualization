
import pandas as pd

# Load the scraped dataset

df = pd.read_csv("books_dataset.csv")

# Display first five rows

print(df.head())

# Dataset information

print(df.info())

# Number of rows and columns

print("Dataset Shape:", df.shape)

# Column names

print("Columns:", df.columns.tolist())

# Check missing values

print("Missing Values:")

print(df.isnull().sum())

# Check duplicate records

print("Duplicate Records:", df.duplicated().sum())


print(df.describe(include ="all"))

print("\nUnique ratings:")

print(df["Rating"].unique())

print("\nUnique availability:")

print(df["Availability"].unique())


print(df.columns.tolist())

rating_map = {

    "One": 1,

    "Two": 2,

    "Three": 3,

    "Four": 4,

    "Five": 5

}

df["Rating"] = df["Rating"].astype(str).str.strip().map(rating_map)

print(df["Rating"].unique())

print(df["Rating"].dtype)



df["Price"] = (

    df["Price"]

    .astype(str)

    .str.replace("£", "", regex=False)

    .str.replace(",", "", regex=False)

    .str.strip()

)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

print("Price data type:", df["Price"].dtype)

print(df["Price"].head())

# Count books for each rating

print("Rating Distribution:")

print(df["Rating"].value_counts().sort_index())

# Average rating

print("Average Rating:", df["Rating"].mean())

# Highest rating

print("Highest Rating:", df["Rating"].max())

# Lowest rating

print("Lowest Rating:", df["Rating"].min())

import matplotlib.pyplot as plt

df["Rating"].value_counts().sort_index().plot(kind="bar")

plt.title("Distribution of Book Ratings")

plt.xlabel("Rating")

plt.ylabel("Number of Books")

plt.xticks(rotation=0)

plt.show()

from scipy.stats import spearmanr

# Check relationship between price and rating

correlation, p_value = spearmanr(

    df["Price"],

    df["Rating"],

    nan_policy="omit"

)

print("Spearman Correlation:", correlation)

print("P-value:", p_value)

if p_value < 0.05:

    print("Reject the Null Hypothesis")

    print("There is a statistically significant relationship.")

else:

    print("Fail to reject the Null Hypothesis")

    print("No statistically significant relationship was found.")

    import matplotlib.pyplot as plt

    plt.scatter(df["Rating"], df["Price"])

    plt.title("Relationship Between Book Rating and Price")

    plt.xlabel("Book Rating")

    plt.ylabel("Book Price")

    plt.show()

    print("Missing Values:")

    print(df.isnull().sum())






print("Data Types:")

print(df.dtypes)

Q1 = df["Price"].quantile(0.25)

Q3 = df["Price"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR

upper = Q3 + 1.5 * IQR

outliers = df[

    (df["Price"] < lower) |

    (df["Price"] > upper)

]

print("Number of Price Outliers:", len(outliers))

print(outliers[["Title", "Price"]])




