import pandas as pd
from pathlib import Path

DATASET_DIR = Path("dataset")

movies = pd.read_csv(DATASET_DIR / "movies.csv")
ratings = pd.read_csv(DATASET_DIR / "ratings.csv")
tags = pd.read_csv(DATASET_DIR / "tags.csv")
links = pd.read_csv(DATASET_DIR / "links.csv")

print("========== DATASET SUMMARY ==========")

print(f"Movies       : {len(movies):,}")
print(f"Ratings      : {len(ratings):,}")
print(f"Tags         : {len(tags):,}")
print(f"Links        : {len(links):,}")

print("\n========== COLUMN INFORMATION ==========")

print("\nMovies:")
print(movies.columns.tolist())

print("\nRatings:")
print(ratings.columns.tolist())

print("\nTags:")
print(tags.columns.tolist())

print("\nLinks:")
print(links.columns.tolist())

print("\n========== FIRST 5 RATINGS ==========")
print(ratings.head())

print("\n========== TOTAL RELATIONSHIPS ==========")

# We will initially treat every rating as a User -> Movie relationship.
print(f"Rating relationships: {len(ratings):,}")