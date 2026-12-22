import re

from chunking import chunks
from rank_bm25 import BM25Okapi


# Step 1: Tokenize the text chunks
tokenized_chunks = []

for chunk in chunks:
    tokens = re.findall(r"\b\w+\b", chunk.page_content.lower())
    tokenized_chunks.append(tokens)


# Step 2: Build the BM25 index
bm25_retriever = BM25Okapi(tokenized_chunks)


# Step 3: Search for relevant chunks
def search_bm25(query, k=5):

    query_tokens = re.findall(r"\b\w+\b", query.lower())

    scores = bm25_retriever.get_scores(query_tokens)

    ranked_results = sorted(
        enumerate(scores),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_results[:k]


# Step 4: Test BM25 retrieval
if __name__ == "__main__":

    query = "Which schemes provide financial assistance to farmers?"

    results = search_bm25(query, k=5)

    print("BM25 retrieval completed!")
    print("Total chunks indexed:", len(tokenized_chunks))

    for i, (chunk_index, score) in enumerate(results, start=1):

        document = chunks[chunk_index]

        print(f"\nResult {i}")
        print("Scheme:", document.metadata["scheme_name"])
        print("BM25 Score:", round(score, 4))
        print("Content:", document.page_content[:300])