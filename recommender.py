
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("data/processed/netflix_cleaned.csv")

# Select required attributes
features = [
    "show_id",
    "title",
    "type",
    "director",
    "cast",
    "country",
    "listed_in",
    "description"
]

df = df[features].copy()

# Handle missing values
text_columns = [
    "director",
    "cast",
    "country",
    "listed_in",
    "description"
]

for column in text_columns:
    df[column] = df[column].fillna("")

# Remove duplicate titles, retaining the first occurrence
df = df.drop_duplicates(subset=["title"], keep="first")

# Reset index
df = df.reset_index(drop=True)

print("Recommendation Dataset Shape:", df.shape)
print(df.head())

# Combine relevant attributes
df["tags"] = (
    df["director"] + " " +
    df["cast"] + " " +
    df["country"] + " " +
    df["listed_in"] + " " +
    df["description"]
)

# Normalize whitespace
df["tags"] = (
    df["tags"]
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

print(df[["title", "tags"]].head())

from sklearn.feature_extraction.text import TfidfVectorizer

# Initialize TF-IDF Vectorizer
tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=10000,
    ngram_range=(1, 2)
)

# Convert text into numerical vectors
tfidf_matrix = tfidf.fit_transform(df["tags"])

print("TF-IDF Matrix Shape:", tfidf_matrix.shape)
print("Number of Features:", len(tfidf.get_feature_names_out()))

from sklearn.metrics.pairwise import cosine_similarity

# Calculate similarity between titles
similarity_matrix = cosine_similarity(tfidf_matrix)

print("Similarity Matrix Shape:", similarity_matrix.shape)

# Display similarity scores for the first title
print("\nSimilarity Scores:")
print(similarity_matrix[0][:10])

def recommend(title, top_n=10):

    # Find the selected title
    title = title.lower().strip()

    matches = df.index[
        df["title"].str.lower() == title
    ].tolist()

    if not matches:
        return pd.DataFrame()

    idx = matches[0]

    # Get similarity scores
    scores = list(enumerate(similarity_matrix[idx]))

    # Sort by similarity score
    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude the selected title
    scores = [
        item for item in scores
        if item[0] != idx
    ]

    # Select top recommendations
    top_scores = scores[:top_n]

    # Prepare output
    recommendations = []

    for index, score in top_scores:
        recommendations.append({
            "title": df.iloc[index]["title"],
            "type": df.iloc[index]["type"],
            "genre": df.iloc[index]["listed_in"],
            "similarity_score": round(score * 100, 2)
        })

    return pd.DataFrame(recommendations)

# Test recommendation system
result = recommend("stranger things", top_n=10)

print("\nRecommended Titles:")
print(result.to_string(index=False))
