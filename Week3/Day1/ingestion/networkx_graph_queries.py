import json

from networkx_graph_store import create_networkx_graph
from entity_extraction import extract_entities
from relationship_mapping import map_relationships


def find_schemes_for_beneficiary(graph, beneficiary_name):

    beneficiary_node = ("Beneficiary", beneficiary_name)

    # Find all nodes pointing towards the beneficiary
    scheme_nodes = graph.predecessors(beneficiary_node)

    schemes = []

    for node in scheme_nodes:

        if graph.nodes[node]["label"] == "Scheme":
            schemes.append(graph.nodes[node]["name"])

    return schemes


if __name__ == "__main__":

    # Load scheme data
    with open(
        "data/agriculture_scheme_details.json",
        "r",
        encoding="utf-8"
    ) as file:
        scheme_data = json.load(file)

    # Extract entities and relationships
    entities = extract_entities(scheme_data)
    relationships = map_relationships(entities)

    # Build the NetworkX graph
    graph = create_networkx_graph(entities, relationships)

    # Query the graph
    results = find_schemes_for_beneficiary(graph, "Farmers")

    print("Schemes available to Farmers:")
    print("Total schemes found:", len(results))

    for index, scheme in enumerate(results, start=1):
        print(f"{index}. {scheme}")