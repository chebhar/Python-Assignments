import json
import networkx as nx

from entity_extraction import extract_entities
from relationship_mapping import map_relationships


def create_networkx_graph(entities, relationships):

    # Create a directed graph
    graph = nx.DiGraph()

    # Step 1: Add Scheme nodes
    for entity in entities:

        graph.add_node(
            ("Scheme", entity["scheme"]),
            label="Scheme",
            name=entity["scheme"],
            funding_pattern=entity["funding_pattern"],
            description=entity["description"],
            source=entity["source"]
        )

    # Step 2: Add connected nodes and relationships
    node_labels = {
        "BELONGS_TO": "Department",
        "AVAILABLE_TO": "Beneficiary",
        "PROVIDES": "Benefit"
    }

    for relationship in relationships:

        source = relationship["source"]
        target = relationship["target"]
        relation_type = relationship["relationship"]

        target_label = node_labels[relation_type]

        graph.add_node(
            (target_label, target),
            label=target_label,
            name=target
        )

        graph.add_edge(
            ("Scheme", source),
            (target_label, target),
            relationship=relation_type
        )

    return graph


if __name__ == "__main__":

    with open(
        "data/agriculture_scheme_details.json",
        "r",
        encoding="utf-8"
    ) as file:
        schemes = json.load(file)

    entities = extract_entities(schemes)
    relationships = map_relationships(entities)

    graph = create_networkx_graph(entities, relationships)

    print("NetworkX graph created successfully!")
    print("Total nodes:", graph.number_of_nodes())
    print("Total relationships:", graph.number_of_edges())

    print("\nNode counts by type:")

    node_counts = {}

    for node, attributes in graph.nodes(data=True):
        label = attributes["label"]
        node_counts[label] = node_counts.get(label, 0) + 1

    for label, count in node_counts.items():
        print(label, ":", count)

    print("\nFirst 5 relationships:")

    for source, target, attributes in list(graph.edges(data=True))[:5]:
        print(
            graph.nodes[source]["name"],
            "--",
            attributes["relationship"],
            "-->",
            graph.nodes[target]["name"]
        )