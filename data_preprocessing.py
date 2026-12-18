
import pandas as pd
import numpy as np
import os

# Load dataset
DATA_PATH = "data/netflix_titles.csv"

df = pd.read_csv(DATA_PATH)

# Display initial records
print("First 5 Records:")
print(df.head())

# Dataset dimensions
print("\nDataset Shape:", df.shape)

# Column names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset information
print("\nDataset Information:")
df.info()

# Count missing values in each column
missing_values = df.isnull().sum()

print("Missing Values:")
print(missing_values)

# Percentage of missing values
missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing Value Percentage:")
print(missing_percentage.round(2))

# Check complete duplicate rows
duplicates = df.duplicated().sum()

print("Number of Duplicate Records:", duplicates)

# Remove duplicate rows
df = df.drop_duplicates()

print("Dataset Shape After Removing Duplicates:", df.shape)

# Columns where missing values should be replaced with empty strings
text_columns = [
    "director",
    "cast",
    "country",
    "listed_in",
    "description"
]

for column in text_columns:
    df[column] = df[column].fillna("")

# Preserve missing values in rating and duration
# They will not be used as text similarity features.

print("Missing Values After Handling:")
print(df.isnull().sum())

# Columns to clean
clean_columns = [
    "type",
    "title",
    "director",
    "cast",
    "country",
    "rating",
    "duration",
    "listed_in",
    "description"
]

for column in clean_columns:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
        .str.lower()
    )

# Replace empty strings with consistent empty values
for column in text_columns:
    df[column] = df[column].replace("nan", "")

print(df[clean_columns].head())

# Convert date_added to datetime
df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

# Convert release_year to numeric
df["release_year"] = pd.to_numeric(
    df["release_year"],
    errors="coerce"
)

print(df[["date_added", "release_year"]].dtypes)

# Combine important features into one column

df["tags"] = (
    df["director"] + " " +
    df["cast"] + " " +
    df["country"] + " " +
    df["listed_in"] + " " +
    df["description"]
)

# Remove unnecessary extra spaces
df["tags"] = df["tags"].str.replace(
    r"\s+", " ", regex=True
).str.strip()

print("Combined Feature Column:")
print(df[["title", "tags"]].head())

# Check final dataset information
print("Final Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

print("\nSample Processed Data:")
print(df[["title", "type", "listed_in", "tags"]].head(10))

# Create processed data folder
os.makedirs("data/processed", exist_ok=True)

# Save cleaned dataset
df.to_csv(
    "data/processed/netflix_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")

# Check rows where date conversion failed
invalid_dates = df[df["date_added"].isna()]

print("Number of invalid or missing dates:", len(invalid_dates))

print("\nAffected records:")
print(invalid_dates[["show_id", "title", "date_added"]].head(20))
