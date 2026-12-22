
import os
import certifi

from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()
os.environ.setdefault("SSL_CERT_FILE", certifi.where())

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")


def search_graph(search_term):

    driver = GraphDatabase.driver(
        NEO4J_URI,
        auth=(NEO4J_USERNAME, NEO4J_PASSWORD)
    )

    query = """
    MATCH (s:Scheme)-[r:AVAILABLE_TO]->(b:Beneficiary)
    WHERE toLower(b.name) CONTAINS toLower($search_term)
    RETURN DISTINCT
        s.name AS scheme,
        s.funding_pattern AS funding_pattern,
        s.description AS description,
        collect(DISTINCT {
            relationship: type(r),
            entity: b.name
        }) AS connections
    """

    try:
        with driver.session() as session:
            result = session.run(query, search_term=search_term)
            return [record.data() for record in result]

    finally:
        driver.close()


if __name__ == "__main__":

    search_term = "Farmers"

    results = search_graph(search_term)

    print("Graph retrieval results:", len(results))

    for result in results[:5]:
        print("\nScheme:", result["scheme"])
        print("Funding:", result["funding_pattern"])
        print("Connections:", result["connections"])
