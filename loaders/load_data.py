import pandas as pd
from pathlib import Path
from config.database import driver

# Dataset location
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"

# Batch size
BATCH_SIZE = 2000


def load_movies():
    print("\nLoading movies...")

    movies = pd.read_csv(DATASET_DIR / "movies.csv")
    total = len(movies)

    with driver.session() as session:
        for start in range(0, total, BATCH_SIZE):
            batch = movies.iloc[start:start + BATCH_SIZE]
            records = batch.to_dict("records")

            session.run("""
                UNWIND $rows AS row
                MERGE (m:Movie {movieId: toInteger(row.movieId)})
                SET m.title = row.title,
                    m.genres = row.genres
            """, rows=records).consume()

            loaded = min(start + BATCH_SIZE, total)
            print(f"Movies loaded: {loaded}/{total}")

    print(f"Movies loading completed: {total}")


def load_ratings():
    print("\nLoading ratings...")

    ratings = pd.read_csv(DATASET_DIR / "ratings.csv")
    total = len(ratings)

    with driver.session() as session:
        for start in range(0, total, BATCH_SIZE):
            batch = ratings.iloc[start:start + BATCH_SIZE]
            records = batch.to_dict("records")

            session.run("""
                UNWIND $rows AS row
                MERGE (u:User {userId: toInteger(row.userId)})
                WITH u, row
                MATCH (m:Movie {movieId: toInteger(row.movieId)})
                MERGE (u)-[r:RATED]->(m)
                SET r.rating = toFloat(row.rating),
                    r.timestamp = toInteger(row.timestamp)
            """, rows=records).consume()

            loaded = min(start + BATCH_SIZE, total)
            print(f"Ratings loaded: {loaded}/{total}")

    print(f"Ratings loading completed: {total}")


def load_tags():
    print("\nLoading tags...")

    tags = pd.read_csv(DATASET_DIR / "tags.csv")
    total = len(tags)

    with driver.session() as session:
        for start in range(0, total, BATCH_SIZE):
            batch = tags.iloc[start:start + BATCH_SIZE]
            records = batch.to_dict("records")

            session.run("""
                UNWIND $rows AS row
                MERGE (u:User {userId: toInteger(row.userId)})
                WITH u, row
                MATCH (m:Movie {movieId: toInteger(row.movieId)})
                MERGE (u)-[t:TAGGED]->(m)
                SET t.tag = row.tag,
                    t.timestamp = toInteger(row.timestamp)
            """, rows=records).consume()

            loaded = min(start + BATCH_SIZE, total)
            print(f"Tags loaded: {loaded}/{total}")

    print(f"Tags loading completed: {total}")


def main():
    try:
        print("================================")
        print("STARTING DATA LOADING")
        print("================================")

        load_movies()
        load_ratings()
        load_tags()

        print("\n================================")
        print("DATA LOADING COMPLETED")
        print("================================")

    finally:
        driver.close()


if __name__ == "__main__":
    main()