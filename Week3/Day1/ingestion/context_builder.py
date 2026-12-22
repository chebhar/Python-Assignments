from integrated_retriever import integrated_search


def build_context(query, graph_search_term=None):

    # Step 1: Get results from hybrid and graph retrieval
    results = integrated_search(
        query=query,
        graph_search_term=graph_search_term,
        k=5,
        candidate_k=10
    )

    context_parts = []
    seen_schemes = set()

    # Step 2: Add hybrid retrieval results
    for document, score in results["hybrid_results"]:

        scheme_name = document.metadata["scheme_name"]

        if scheme_name not in seen_schemes:
            context_parts.append(
                f"Source: Hybrid Retrieval\n"
                f"Scheme: {scheme_name}\n"
                f"Details:\n{document.page_content}"
            )

            seen_schemes.add(scheme_name)

    # Step 3: Add graph retrieval results
    for result in results["graph_results"]:

        scheme_name = result["scheme"]

        if scheme_name not in seen_schemes:
            context_parts.append(
                f"Source: Knowledge Graph\n"
                f"Scheme: {scheme_name}\n"
                f"Funding Pattern: {result['funding_pattern']}\n"
                f"Description: {result['description']}"
            )

            seen_schemes.add(scheme_name)

    # Step 4: Combine all context sections
    context = "\n\n".join(context_parts)

    return context


if __name__ == "__main__":

    query = "Which schemes provide financial assistance to farmers?"

    context = build_context(
        query=query,
        graph_search_term="Farmers"
    )

    print("\nCOMBINED CONTEXT")
    print("=" * 60)
    print(context)

    print("\nTotal characters in context:", len(context))