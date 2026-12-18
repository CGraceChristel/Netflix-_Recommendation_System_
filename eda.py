import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load processed dataset
df = pd.read_csv("data/processed/netflix_cleaned.csv")

# Visualization settings
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

print("Dataset Shape:", df.shape)
print(df.head())
# Count content types
type_counts = df["type"].value_counts()

print("Content Type Distribution:")
print(type_counts)

# Plot pie chart
plt.figure(figsize=(7, 7))

plt.pie(
    type_counts,
    labels=type_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=(0.05, 0),
    colors=["#E50914", "#221F1F"]
)

plt.title("Distribution of Movies and TV Shows")
plt.show()
# Split genres and count occurrences
genre_counts = (
    df["listed_in"]
    .dropna()
    .str.split(", ")
    .explode()
    .value_counts()
    .head(10)
)

print("Top 10 Genres:")
print(genre_counts)

# Plot bar chart
plt.figure(figsize=(12, 6))

sns.barplot(
    x=genre_counts.values,
    y=genre_counts.index,
    hue=genre_counts.index,
    palette="Reds_r",
    legend=False
)

plt.title("Top 10 Genres on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")

plt.tight_layout()
plt.show()
# Count titles by release year
year_counts = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(14, 6))

plt.plot(
    year_counts.index,
    year_counts.values,
    color="#E50914",
    linewidth=2
)

plt.title("Netflix Content Distribution by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.tight_layout()
plt.show()

print("Most Common Release Years:")
print(year_counts.sort_values(ascending=False).head(10))
# Split country names and count occurrences
country_counts = (
    df["country"]
    .dropna()
    .str.split(", ")
    .explode()
    .str.strip()
    .replace("", np.nan)
    .dropna()
    .value_counts()
    .head(10)
)

print("Top 10 Content-Producing Countries:")
print(country_counts)

# Plot horizontal bar chart
plt.figure(figsize=(12, 6))

sns.barplot(
    x=country_counts.values,
    y=country_counts.index,
    hue=country_counts.index,
    palette="Reds_r",
    legend=False
)

plt.title("Top 10 Countries by Netflix Titles")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

plt.tight_layout()
plt.show()
# Count ratings
rating_counts = df["rating"].value_counts().head(15)

print("Content Ratings:")
print(rating_counts)

# Plot chart
plt.figure(figsize=(12, 6))

sns.barplot(
    x=rating_counts.index,
    y=rating_counts.values,
    hue=rating_counts.index,
    palette="Reds_r",
    legend=False
)

plt.title("Distribution of Netflix Content Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
# Group content by year and type
year_type = (
    df.groupby(["release_year", "type"])
    .size()
    .reset_index(name="count")
)

# Plot trend
plt.figure(figsize=(14, 6))

sns.lineplot(
    data=year_type,
    x="release_year",
    y="count",
    hue="type"
)

plt.title("Movies vs TV Shows by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.tight_layout()
plt.show()
