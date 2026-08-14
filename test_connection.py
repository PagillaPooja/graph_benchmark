from neo4j import GraphDatabase
from dotenv import load_dotenv
import os

load_dotenv()

URI = os.getenv("COGNODB_URI")
USER = os.getenv("COGNODB_USER")
PASSWORD = os.getenv("COGNODB_PASSWORD")

print("URI:", URI)
print("USER:", USER)
print("PASSWORD LENGTH:", len(PASSWORD or ""))

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

try:
    driver.verify_connectivity()
    print("SUCCESS! Connected to CognoDB.")

    with driver.session() as session:
        result = session.run("RETURN 1 AS test")
        print(result.single()["test"])

except Exception as e:
    print("CONNECTION FAILED:")
    print(e)

finally:
    driver.close()