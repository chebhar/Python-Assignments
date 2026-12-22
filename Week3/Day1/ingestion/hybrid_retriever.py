from chunking import chunks
from embeddings import embeddings_model
from retriever import search_bm25
from langchain_community.vectorstores import FAISS


# Load the existing FAISS index
vector_store = FAISS.load_local(
    "faiss_index",
    embeddings_model,
    allow_dangerous_deserialization=True
)


def normalize_scores(scores, lower_is_better=False):

    if not scores:
        return {}

    min_score = min(scores.values())
    max_score = max(scores.values())

    normalized = {}

    for key, score in scores.items():

        if max_score == min_score:
            normalized[key] = 0.5

        elif lower_is_better:
            normalized[key] = (
                (max_score - score) / (max_score - min_score)
            )

        else:
            normalized[key] = (
                (score - min_score) / (max_score - min_score)
            )

    return normalized


def hybrid_search(query, k=5, candidate_k=10):

    # Step 1: FAISS retrieval
    faiss_results = vector_store.similarity_search_with_score(
        query,
        k=candidate_k
    )

    # Step 2: BM25 retrieval
    bm25_results = search_bm25(
        query,
        k=candidate_k
    )

    # Step 3: Store the retrieved documents and their scores
    documents = {}
    faiss_scores = {}
    bm25_scores = {}

    for document, score in faiss_results:

        key = (
            document.metadata["scheme_name"],
            document.page_content
        )

        documents[key] = document
        faiss_scores[key] = float(score)

    for chunk_index, score in bm25_results:

        document = chunks[chunk_index]

        key = (
            document.metadata["scheme_name"],
            document.page_content
        )

        documents[key] = document
        bm25_scores[key] = float(score)

    # Step 4: Normalize both sets of scores
    normalized_faiss = normalize_scores(
        faiss_scores,
        lower_is_better=True
    )

    normalized_bm25 = normalize_scores(
        bm25_scores
    )

    # Step 5: Combine normalized scores
    hybrid_scores = {}

    for key in documents:

        faiss_score = normalized_faiss.get(key, 0)
        bm25_score = normalized_bm25.get(key, 0)

        hybrid_scores[key] = (
            0.5 * faiss_score +
            0.5 * bm25_score
        )

    # Step 6: Rank results by combined score
    ranked_results = sorted(
        hybrid_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return [
        (documents[key], score)
        for key, score in ranked_results[:k]
    ]


if __name__ == "__main__":

    query = "Which schemes provide financial assistance to farmers?"

    results = hybrid_search(
        query,
        k=5,
        candidate_k=10
    )

    print("Hybrid retrieval with score normalization completed!")

    for i, (document, score) in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("Scheme:", document.metadata["scheme_name"])
        print("Hybrid Score:", round(score, 4))
        print("Content:", document.page_content[:300])