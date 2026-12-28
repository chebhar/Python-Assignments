
import pickle
import html
import textwrap
from pathlib import Path

from pyvis.network import Network


# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent
GRAPH_FILE = BASE_DIR / "graph_store" / "schemes_graph.pkl"


# ==========================================================
# 2. LOAD KNOWLEDGE GRAPH
# ==========================================================

def load_graph():

    if not GRAPH_FILE.exists():
        raise FileNotFoundError(
            f"Knowledge Graph not found: {GRAPH_FILE}"
        )

    with open(GRAPH_FILE, "rb") as file:
        return pickle.load(file)


# ==========================================================
# 3. WRAP NODE LABELS
# ==========================================================

def wrap_label(name, width=25, max_lines=3):

    lines = textwrap.wrap(
        name,
        width=width,
        break_long_words=False
    )

    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] += "..."

    return "\n".join(lines)


# ==========================================================
# 4. FILTER GRAPH BY CATEGORY
# ==========================================================

def filter_graph(graph, category_filter):

    if category_filter == "All categories":
        return graph.copy()

    category_nodes = [
        node
        for node, attributes in graph.nodes(data=True)
        if (
            attributes.get("node_type") == "Category"
            and attributes.get("name") == category_filter
        )
    ]

    if not category_nodes:
        return graph.copy()

    allowed_nodes = set(category_nodes)

    for category_node in category_nodes:

        for scheme_node in graph.neighbors(category_node):

            allowed_nodes.add(scheme_node)

            for component_node in graph.neighbors(scheme_node):

                if component_node != category_node:
                    allowed_nodes.add(component_node)

    return graph.subgraph(allowed_nodes).copy()


# ==========================================================
# 5. FIND MATCHING GRAPH NODES
# ==========================================================

def find_matching_nodes(graph, graph_results):

    matching_nodes = set()

    for node, attributes in graph.nodes(data=True):

        node_name = attributes.get(
            "name",
            ""
        ).lower()

        if not node_name:
            continue

        for result in graph_results:

            if node_name in result.lower():

                matching_nodes.add(node)
                break

    return matching_nodes


# ==========================================================
# 6. BUILD QUESTION-SPECIFIC GRAPH
# ==========================================================

def build_relevant_graph(graph, matching_nodes):

    relevant_nodes = set()

    for matched_node in matching_nodes:

        relevant_nodes.add(matched_node)

        attributes = graph.nodes[matched_node]
        node_type = attributes.get("node_type")

        # Include category and components for a matched scheme
        if node_type == "Scheme":

            for neighbour in graph.neighbors(matched_node):

                neighbour_type = graph.nodes[neighbour].get(
                    "node_type"
                )

                if neighbour_type in ["Category", "Component"]:
                    relevant_nodes.add(neighbour)

        # Include parent scheme and category for a component
        elif node_type == "Component":

            for parent_node in graph.neighbors(matched_node):

                parent_type = graph.nodes[parent_node].get(
                    "node_type"
                )

                if parent_type == "Scheme":

                    relevant_nodes.add(parent_node)

                    for category_node in graph.neighbors(parent_node):

                        if graph.nodes[category_node].get(
                            "node_type"
                        ) == "Category":

                            relevant_nodes.add(category_node)

        # Include schemes under a matched category
        elif node_type == "Category":

            relevant_nodes.update(
                graph.neighbors(matched_node)
            )

    if not relevant_nodes:
        return graph.subgraph([]).copy()

    return graph.subgraph(relevant_nodes).copy()


# ==========================================================
# 7. CREATE INTERACTIVE KNOWLEDGE GRAPH
# ==========================================================

def create_graph_html(
    graph_results=None,
    highlight_relevant=False,
    category_filter="All categories"
):

    full_graph = load_graph()

    # Apply category filter
    filtered_graph = filter_graph(
        full_graph,
        category_filter
    )

    matched_nodes = set()

    # Build question-specific graph when requested
    if highlight_relevant:

        matched_nodes = find_matching_nodes(
            filtered_graph,
            graph_results or []
        )

        if not matched_nodes:

            return """
            <div style="
                background:#101820;
                color:white;
                padding:40px;
                height:400px;
                text-align:center;
                border-radius:12px;
                font-family:Arial;
            ">
                <h3>No matching graph entities found</h3>
                <p>Try another question or explore the complete graph.</p>
            </div>
            """

        graph = build_relevant_graph(
            filtered_graph,
            matched_nodes
        )

    else:

        graph = filtered_graph


    # ======================================================
    # 8. CREATE NETWORK
    # ======================================================

    network = Network(
        height="780px",
        width="100%",
        directed=True,
        bgcolor="#080D18",
        font_color="#FFFFFF",
        cdn_resources="in_line"
    )


    # ======================================================
    # 9. FORCE-DIRECTED NETWORK CONFIGURATION
    # ======================================================

    network.set_options("""
    {
        "layout": {
            "hierarchical": {
                "enabled": false
            }
        },
        "physics": {
            "enabled": true,
            "solver": "forceAtlas2Based",
            "forceAtlas2Based": {
                "gravitationalConstant": -85,
                "centralGravity": 0.015,
                "springLength": 210,
                "springConstant": 0.06,
                "damping": 0.55,
                "avoidOverlap": 1
            },
            "minVelocity": 0.75,
            "stabilization": {
                "enabled": true,
                "iterations": 1000,
                "updateInterval": 50,
                "fit": true
            }
        },
        "nodes": {
            "font": {
                "face": "Arial",
                "size": 20,
                "color": "#FFFFFF",
                "strokeWidth": 0
            },
            "borderWidth": 3,
            "borderWidthSelected": 5,
            "margin": 16,
            "widthConstraint": {
                "minimum": 160,
                "maximum": 230
            },
            "shapeProperties": {
                "borderRadius": 12
            }
        },
        "edges": {
            "width": 2.5,
            "color": {
                "color": "#8190A5",
                "highlight": "#FFFFFF",
                "hover": "#D7F36A"
            },
            "arrows": {
                "to": {
                    "enabled": true,
                    "scaleFactor": 0.8
                }
            },
            "font": {
                "size": 14,
                "face": "Arial",
                "color": "#E2E8F0",
                "align": "middle",
                "strokeWidth": 4,
                "strokeColor": "#080D18"
            },
            "smooth": {
                "enabled": true,
                "type": "dynamic"
            }
        },
        "interaction": {
            "hover": true,
            "navigationButtons": true,
            "keyboard": true,
            "dragNodes": true,
            "dragView": true,
            "zoomView": true,
            "multiselect": true
        }
    }
    """)


    # ======================================================
    # 10. NODE COLOURS
    # ======================================================

    node_styles = {

        "Category": {
            "background": "#D7F36A",
            "border": "#B8D83D",
            "font": "#172B46",
            "shape": "box",
            "size": 38
        },

        "Scheme": {
            "background": "#35C6B2",
            "border": "#159783",
            "font": "#082E2A",
            "shape": "box",
            "size": 29
        },

        "Component": {
            "background": "#FFB86B",
            "border": "#E58A35",
            "font": "#38200C",
            "shape": "dot",
            "size": 24
        }
    }


    # ======================================================
    # 11. ADD NODES
    # ======================================================

    for node, attributes in graph.nodes(data=True):

        node_type = attributes.get(
            "node_type",
            "Unknown"
        )

        node_name = attributes.get(
            "name",
            str(node)
        )

        style = node_styles.get(
            node_type,
            {
                "background": "#AAB7C4",
                "border": "#64748B",
                "font": "#172B46",
                "shape": "dot",
                "size": 22
            }
        )

        background = style["background"]
        border = style["border"]
        font_colour = style["font"]

        # Highlight question-matched nodes
        if node in matched_nodes:

            background = "#FF6876"
            border = "#FF304D"
            font_colour = "#FFFFFF"

        tooltip = (
            f"<b>{html.escape(node_name)}</b><br>"
            f"Type: {html.escape(node_type)}"
        )

        if attributes.get("category"):

            tooltip += (
                "<br>Category: "
                + html.escape(attributes["category"])
            )

        if attributes.get("parent_scheme"):

            tooltip += (
                "<br>Parent scheme: "
                + html.escape(attributes["parent_scheme"])
            )

        network.add_node(
            node,
            label=wrap_label(node_name),
            title=tooltip,
            color={
                "background": background,
                "border": border
            },
            font={
                "color": font_colour,
                "size": 20,
                "face": "Arial"
            },
            shape=style["shape"],
            size=style["size"],
            borderWidth=4 if node in matched_nodes else 3
        )


    # ======================================================
    # 12. ADD RELATIONSHIPS
    # ======================================================

    for source, target, attributes in graph.edges(data=True):

        relationship = attributes.get(
            "relationship",
            "CONNECTED_TO"
        )

        relationship_labels = {
            "CONTAINS": "Includes",
            "HAS_COMPONENT": "Has component"
        }

        relationship_label = relationship_labels.get(
            relationship,
            relationship.replace("_", " ").title()
        )

        network.add_edge(
            source,
            target,
            label=relationship_label,
            width=2.5,
            color="#8190A5"
        )


    # ======================================================
    # 13. GENERATE HTML
    # ======================================================

    graph_html = network.generate_html()


    # ======================================================
    # 14. ADD LEGEND
    # ======================================================

    legend = """
    <div style="
        position:absolute;
        top:15px;
        left:15px;
        z-index:1000;
        background:#111C2E;
        color:#FFFFFF;
        padding:15px 20px;
        border-radius:12px;
        border:1px solid #35445B;
        box-shadow:0 4px 15px rgba(0,0,0,0.4);
        font-family:Arial,sans-serif;
        font-size:14px;
        min-width:190px;
    ">

        <div style="
            font-size:16px;
            font-weight:bold;
            margin-bottom:12px;
        ">
            Knowledge Graph Legend
        </div>

        <div style="margin-bottom:8px;">
            <span style="color:#D7F36A;">●</span>
            Category
        </div>

        <div style="margin-bottom:8px;">
            <span style="color:#35C6B2;">●</span>
            Scheme
        </div>

        <div style="margin-bottom:8px;">
            <span style="color:#FFB86B;">●</span>
            Component
        </div>

        <div style="margin-bottom:8px;">
            <span style="color:#FF6876;">●</span>
            Matched node
        </div>

        <div style="
            border-top:1px solid #35445B;
            margin-top:12px;
            padding-top:10px;
            color:#B8C5D6;
            font-size:12px;
        ">
            Drag nodes to explore.<br>
            Use controls to zoom and pan.
        </div>

    </div>
    """

    graph_html = graph_html.replace(
        "<body>",
        "<body>" + legend,
        1
    )


    # ======================================================
    # 15. FIT GRAPH AFTER STABILIZATION
    # ======================================================

    fit_script = """
    <script>

        window.addEventListener("load", function() {

            if (typeof network !== "undefined") {

                network.once(
                    "stabilizationIterationsDone",
                    function() {

                        network.fit({
                            animation: {
                                duration: 700,
                                easingFunction: "easeInOutQuad"
                            }
                        });

                        network.setOptions({
                            physics: {
                                enabled: false
                            }
                        });

                    }
                );

            }

        });

    </script>
    """

    graph_html = graph_html.replace(
        "</body>",
        fit_script + "</body>",
        1
    )

    return graph_html
