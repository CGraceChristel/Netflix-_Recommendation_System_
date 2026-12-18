
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from recommender import recommend
# Load cleaned dataset
df = pd.read_csv("data/processed/netflix_cleaned.csv")

# Prepare genre information
df["listed_in"] = df["listed_in"].fillna("")

# Function to calculate genre overlap
def calculate_genre_overlap(title1, title2):

    movie1 = df[df["title"].str.lower() == title1.lower()]
    movie2 = df[df["title"].str.lower() == title2.lower()]

    if movie1.empty or movie2.empty:
        return 0

    genres1 = set(movie1.iloc[0]["listed_in"].lower().split(", "))
    genres2 = set(movie2.iloc[0]["listed_in"].lower().split(", "))

    if not genres1 or not genres2:
        return 0

    common = genres1.intersection(genres2)
    total = genres1.union(genres2)

    return len(common) / len(total)


# Precision@K
def precision_at_k(recommendations, actual_title, k=10):

    relevant = 0

    for title in recommendations[:k]:
        if calculate_genre_overlap(actual_title, title) > 0:
            relevant += 1

    return relevant / k

# Test multiple titles

test_titles = [
    "Da 5 Bloods",
    "The Trial of the Chicago 7",
    "Breaking Bad",
    "Ma Rainey's Black Bottom",
    "Dark"
]

print("\nRECOMMENDATION EVALUATION")
print("=" * 45)

for actual_title in test_titles:

    results = recommend(actual_title, top_n=10)

    if results.empty:
        print(f"\n{actual_title}: Title not found")
        continue

    recommended_titles = results["title"].tolist()

    precision5 = precision_at_k(
        recommended_titles,
        actual_title,
        k=5
    )

    precision10 = precision_at_k(
        recommended_titles,
        actual_title,
        k=10
    )

    print(f"\nInput Title: {actual_title}")
    print("Precision@5:", round(precision5, 3))
    print("Precision@10:", round(precision10, 3))
