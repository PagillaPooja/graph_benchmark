from config.database import driver


def main():
    try:
        with driver.session() as session:

            print("================================")
            print("CREATING DATABASE INDEXES")
            print("================================")

            session.run("""
                CREATE INDEX movie_id_index IF NOT EXISTS
                FOR (m:Movie)
                ON (m.movieId)
            """).consume()

            print("Movie index created.")

            session.run("""
                CREATE INDEX user_id_index IF NOT EXISTS
                FOR (u:User)
                ON (u.userId)
            """).consume()

            print("User index created.")

            print("\n================================")
            print("INDEX CREATION COMPLETED")
            print("================================")

    finally:
        driver.close()


if __name__ == "__main__":
    main()