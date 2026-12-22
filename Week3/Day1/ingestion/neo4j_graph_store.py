
import os
import json
import certifi

from dotenv import load_dotenv
from neo4j import GraphDatabase

from entity_extraction import extract_entities
from relationship_mapping import map_relationships


# Load environment variables and configure SSL
load_dotenv()

os.environ.setdefault("SSL_CERT_FILE", certifi.where())

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")


def store_graph(entities, relationships):

    driver = GraphDatabase.driver(
        NEO4J_URI,
        auth=(NEO4J_USERNAME, NEO4J_PASSWORD)
    )

    try:
        with driver.session() as session:

            # Step 1: Create Scheme nodes and store their properties
            for entity in entities:

                session.run(
                    """
                    MERGE (s:Scheme {name: $scheme})
                    SET s.funding_pattern = $funding_pattern,
                        s.description = $description,
                        s.source = $source
                    """,
                    scheme=entity["scheme"],
                    funding_pattern=entity["funding_pattern"],
                    description=entity["description"],
                    source=entity["source"]
                )

            # Step 2: Create relationships and connected nodes
            for relationship in relationships:

                source = relationship["source"]
                target = relationship["target"]
                relation_type = relationship["relationship"]

                if relation_type == "BELONGS_TO":

                    query = """
                    MATCH (s:Scheme {name: $source})
                    MERGE (d:Department {name: $target})
                    MERGE (s)-[:BELONGS_TO]->(d)
                    """

                elif relation_type == "AVAILABLE_TO":

                    query = """
                    MATCH (s:Scheme {name: $source})
                    MERGE (b:Beneficiary {name: $target})
                    MERGE (s)-[:AVAILABLE_TO]->(b)
                    """

                elif relation_type == "PROVIDES":

                    query = """
                    MATCH (s:Scheme {name: $source})
                    MERGE (b:Benefit {name: $target})
                    MERGE (s)-[:PROVIDES]->(b)
                    """

                else:
                    continue

                session.run(
                    query,
                    source=source,
                    target=target
                )

        print("Graph storage completed successfully!")
        print("Scheme nodes processed:", len(entities))
        print("Relationships processed:", len(relationships))

    finally:
        driver.close()


if __name__ == "__main__":

    with open(
        "data/agriculture_scheme_details.json",
        "r",
        encoding="utf-8"
    ) as file:
        schemes = json.load(file)

    entities = extract_entities(schemes)
    relationships = map_relationships(entities)

    store_graph(entities, relationships)
