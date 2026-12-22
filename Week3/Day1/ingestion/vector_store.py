from chunking import chunks
from embeddings import embeddings_model
from langchain_community.vectorstores import FAISS


def create_vector_store():

    # Create FAISS vector store
    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings_model
    )

    print("FAISS vector store created successfully!")
    print("Total vectors stored:", vector_store.index.ntotal)

    # Save the vector store locally
    vector_store.save_local("faiss_index")

    print("FAISS vector store saved successfully!")

    return vector_store


def search_schemes(vector_store, query, k=5):

    results = vector_store.similarity_search_with_score(
        query,
        k=k
    )

    for i, (document, score) in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("Scheme:", document.metadata["scheme_name"])
        print("Score:", score)
        print("Content:", document.page_content[:300])


if __name__ == "__main__":

    vector_store = create_vector_store()

    query = "Which schemes provide financial assistance to farmers?"

    search_schemes(
        vector_store,
        query,
        k=5
    )