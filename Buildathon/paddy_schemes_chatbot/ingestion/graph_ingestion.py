
import json
import pickle
from pathlib import Path

import networkx as nx


# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

CATALOG_FILE = BASE_DIR / "data" / "schemes_catalog.json"
GRAPH_FILE = BASE_DIR / "graph_store" / "schemes_graph.pkl"


# 2. Load the structured scheme catalogue
if not CATALOG_FILE.exists():
    raise FileNotFoundError(
        f"Scheme catalogue not found: {CATALOG_FILE}"
    )

with open(CATALOG_FILE, "r", encoding="utf-8") as file:
    catalog = json.load(file)


# 3. Create an empty Knowledge Graph
graph = nx.Graph()


# 4. Create category and scheme nodes
scheme_count = 0
component_count = 0

for category in catalog["categories"]:

    category_id = category["category_id"]
    category_name = category["category_name"]

    # Create category node
    graph.add_node(
        category_id,
        node_type="Category",
        name=category_name
    )

    for scheme in category["schemes"]:

        scheme_id = scheme["scheme_id"]
        scheme_name = scheme["scheme_name"]

        # Create scheme node
        graph.add_node(
            scheme_id,
            node_type="Scheme",
            name=scheme_name,
            category=category_name
        )

        # Connect scheme to its category
        graph.add_edge(
            category_id,
            scheme_id,
            relationship="CONTAINS"
        )

        scheme_count += 1

        # 5. Create component nodes, when available
        for component in scheme.get("components", []):

            component_id = (
                f"{scheme_id}_COMP_{component_count + 1}"
            )

            graph.add_node(
                component_id,
                node_type="Component",
                name=component,
                parent_scheme=scheme_name
            )

            graph.add_edge(
                scheme_id,
                component_id,
                relationship="HAS_COMPONENT"
            )

            component_count += 1


# 6. Save the Knowledge Graph
GRAPH_FILE.parent.mkdir(parents=True, exist_ok=True)

with open(GRAPH_FILE, "wb") as file:
    pickle.dump(graph, file)


# 7. Display graph creation summary
print("\nKnowledge Graph created successfully!")

print("Total nodes:", graph.number_of_nodes())
print("Total relationships:", graph.number_of_edges())
print("Total scheme nodes:", scheme_count)
print("Total component nodes:", component_count)
print("Total category nodes:", len(catalog["categories"]))
print("Graph saved at:", GRAPH_FILE)
