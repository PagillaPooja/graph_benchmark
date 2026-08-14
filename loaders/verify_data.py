from config.database import driver


def main():
    try:
        with driver.session() as session:

            print("================================")
            print("CognoDB DATA VERIFICATION")
            print("================================")

            result = session.run("""
                MATCH (m:Movie)
                RETURN count(m) AS movies
            """)
            print("Movies:", result.single()["movies"])

            result = session.run("""
                MATCH (u:User)
                RETURN count(u) AS users
            """)
            print("Users:", result.single()["users"])

            result = session.run("""
                MATCH ()-[r:RATED]->()
                RETURN count(r) AS ratings
            """)
            print("Ratings:", result.single()["ratings"])

            result = session.run("""
                MATCH ()-[t:TAGGED]->()
                RETURN count(t) AS tags
            """)
            print("Tags:", result.single()["tags"])

            print("\n================================")
            print("VERIFICATION COMPLETED")
            print("================================")

    finally:
        driver.close()


if __name__ == "__main__":
    main()