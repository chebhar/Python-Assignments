
import os
import pickle
import re
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


# ==========================================================
# 1. DEFINE PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

VECTOR_DB_PATH = BASE_DIR / "vector_store"
GRAPH_FILE = BASE_DIR / "graph_store" / "schemes_graph.pkl"

load_dotenv(BASE_DIR / ".env")


# ==========================================================
# 2. WORDS TO IGNORE DURING GRAPH MATCHING
# ==========================================================

STOP_WORDS = {
    "what", "which", "who", "where", "when", "why", "how",
    "are", "is", "the", "a", "an", "for", "of", "in",
    "on", "to", "and", "or", "with", "available",
    "schemes", "scheme", "farmers", "farmer",
    "tell", "me", "about", "explain", "list",
    "give", "details", "information"
}


GENERIC_AGRICULTURE_WORDS = {
    "crop",
    "agriculture",
    "agricultural",
    "farming",
    "farm"
}


# ==========================================================
# 3. LOAD THE FAISS VECTOR STORE
# ==========================================================

def load_vector_store():

    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY not found in .env")

    if not VECTOR_DB_PATH.exists():
        raise FileNotFoundError("FAISS vector store not found")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    return FAISS.load_local(
        str(VECTOR_DB_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )


# ==========================================================
# 4. LOAD THE KNOWLEDGE GRAPH
# ==========================================================

def load_knowledge_graph():

    if not GRAPH_FILE.exists():
        raise FileNotFoundError("Knowledge Graph file not found")

    with open(GRAPH_FILE, "rb") as file:
        return pickle.load(file)


# ==========================================================
# 5. VECTOR SEARCH - EXISTING FUNCTION
# ==========================================================

def vector_search(question, k=3):

    results = vector_search_with_scores(
        question,
        k=k
    )

    # Preserve the existing return format:
    # A list containing document text.
    return [
        item["content"]
        for item in results
    ]


# ==========================================================
# 6. VECTOR SEARCH - WITH DIAGNOSTIC INFORMATION
# ==========================================================

def vector_search_with_scores(question, k=3):

    vector_store = load_vector_store()

    results = vector_store.similarity_search_with_score(
        question,
        k=k
    )

    detailed_results = []

    for rank, (document, score) in enumerate(
        results,
        start=1
    ):

        detailed_results.append({

            "rank": rank,

            "content": document.page_content,

            # Raw FAISS distance score.
            # This is not a percentage.
            "score": float(score),

            "metadata": document.metadata

        })

    return detailed_results


# ==========================================================
# 7. PREPARE QUESTION WORDS FOR GRAPH SEARCH
# ==========================================================

def extract_search_words(question):

    question_words = set(
        re.findall(
            r"\b[a-zA-Z]+\b",
            question.lower()
        )
    )

    meaningful_words = question_words - STOP_WORDS

    if not meaningful_words:
        return set()

    specific_words = (
        meaningful_words - GENERIC_AGRICULTURE_WORDS
    )

    if specific_words:
        return specific_words

    return meaningful_words


# ==========================================================
# 8. GRAPH SEARCH - EXISTING FUNCTION
# ==========================================================

def graph_search(question, k=3):

    results = graph_search_detailed(
        question,
        k=k
    )

    # Preserve the existing return format:
    # A list containing graph descriptions.
    return [
        item["description"]
        for item in results
    ]


# ==========================================================
# 9. GRAPH SEARCH - WITH DIAGNOSTIC INFORMATION
# ==========================================================

def graph_search_detailed(question, k=3):

    graph = load_knowledge_graph()

    search_words = extract_search_words(question)

    if not search_words:
        return []

    results = []

    # Search Scheme and Component nodes
    for node, attributes in graph.nodes(data=True):

        node_type = attributes.get("node_type")

        if node_type not in ["Scheme", "Component"]:
            continue

        node_name = attributes.get("name", "")
        node_text = node_name.lower()

        matched_words = [
            word
            for word in search_words
            if word in node_text
        ]

        if not matched_words:
            continue

        # Existing lexical matching score
        match_score = sum(
            len(word)
            for word in matched_words
        )

        if node_type == "Component":

            parent_scheme = attributes.get(
                "parent_scheme",
                ""
            )

            description = (
                f"Component: {node_name}. "
                f"Parent scheme: {parent_scheme}."
            )

        else:

            parent_scheme = ""
            description = node_name

        results.append({

            "node_id": str(node),

            "name": node_name,

            "node_type": node_type,

            "description": description,

            "matched_keywords": sorted(matched_words),

            "matches": len(matched_words),

            "score": match_score,

            "parent_scheme": parent_scheme

        })

    # Rank by number of matching keywords,
    # followed by the existing specificity score.
    results.sort(
        key=lambda item: (
            item["matches"],
            item["score"]
        ),
        reverse=True
    )

    # Assign rank after sorting
    for rank, item in enumerate(
        results[:k],
        start=1
    ):

        item["rank"] = rank

    return results[:k]
