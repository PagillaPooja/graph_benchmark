from config.database import driver


def main():
    query = """
    MATCH (m:Movie)<-[r:RATED]-()
    WITH
        m,
        avg(r.rating) AS avg_rating,
        count(r) AS rating_count
    WHERE rating_count >= 10
    RETURN
        m.movieId AS movie_id,
        m.title AS title,
        avg_rating,
        rating_count
    ORDER BY avg_rating DESC
    LIMIT 10
    """

    try:
        with driver.session() as session:

            print("================================")
            print("TOP RATED MOVIES CHECK")
            print("================================")

            result = session.run(query)

            records = list(result)

            print(f"\nMovies returned: {len(records)}\n")

            for i, record in enumerate(records, start=1):
                print(
                    f"{i}. {record['title']} | "
                    f"Rating: {record['avg_rating']:.2f} | "
                    f"Ratings: {record['rating_count']}"
                )

            print("\n================================")
            print("QUERY CHECK COMPLETED")
            print("================================")

    finally:
        driver.close()


if __name__ == "__main__":
    main()