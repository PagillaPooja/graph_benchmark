from config.database import driver

try:
    with driver.session() as session:

        result = session.run(
            "MATCH (m:Movie) RETURN count(m) AS count"
        )
        print("Movies:", result.single()["count"])

        result = session.run(
            "MATCH (u:User) RETURN count(u) AS count"
        )
        print("Users:", result.single()["count"])

        result = session.run(
            "MATCH ()-[r:RATED]->() RETURN count(r) AS count"
        )
        print("Ratings:", result.single()["count"])

        result = session.run(
            "MATCH ()-[t:TAGGED]->() RETURN count(t) AS count"
        )
        print("Tags:", result.single()["count"])

finally:
    driver.close()