
from hybrid_retriever import hybrid_search
from graph_retriever import search_graph


def integrated_search(
    query,
    graph_search_term=None,
    k=5,
    candidate_k=10
):

    # Step 1: Retrieve documents using FAISS + BM25
    hybrid_results = hybrid_search(
        query,
        k=k,
        candidate_k=candidate_k
    )

    # Step 2: Retrieve related schemes from Neo4j
    graph_results = []

    if graph_search_term:

        try:
            graph_results = search_graph(graph_search_term)

        except Exception as error:
            print("Graph retrieval unavailable:", error)
            graph_results = []

    # Step 3: Return results from both retrieval sources
    return {
        "hybrid_results": hybrid_results,
        "graph_results": graph_results
    }


if __name__ == "__main__":

    query = "Which schemes provide financial assistance to farmers?"

    results = integrated_search(
        query=query,
        graph_search_term="Farmers",
        k=5,
        candidate_k=10
    )

    print("\nHYBRID RETRIEVAL RESULTS")

    for index, (document, score) in enumerate(
        results["hybrid_results"],
        start=1
    ):
        print(f"\nResult {index}")
        print("Scheme:", document.metadata["scheme_name"])
        print("Score:", round(score, 4))
        print("Content:", document.page_content[:200])

    print("\nGRAPH RETRIEVAL RESULTS")
    print("Total schemes:", len(results["graph_results"]))

    for result in results["graph_results"][:5]:
        print("Scheme:", result["scheme"])
        print("Funding:", result["funding_pattern"])
