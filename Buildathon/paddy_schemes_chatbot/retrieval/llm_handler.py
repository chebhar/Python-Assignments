
import os
import re
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from retrieval.retriever import vector_search, graph_search
from retrieval.scheme_counter import count_schemes

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in .env")

client = OpenAI()


def is_scheme_count_question(question):
    question_lower = question.lower()

    count_patterns = [
        r"\bhow many\b",
        r"\bnumber of\b",
        r"\btotal number\b",
        r"\btotal schemes\b"
    ]

    has_count_intent = any(
        re.search(pattern, question_lower)
        for pattern in count_patterns
    )

    has_scheme_keyword = bool(
        re.search(r"\bschemes?\b", question_lower)
    )

    return has_count_intent and has_scheme_keyword


def answer_scheme_count(question):
    question_lower = question.lower()

    mentions_central = bool(
        re.search(r"\bcentral\b", question_lower)
    )

    mentions_state = (
        "tamil nadu" in question_lower
        or bool(re.search(r"\bstate\b", question_lower))
    )

    if mentions_central and mentions_state:
        tamil_nadu_count = count_schemes("Tamil Nadu")
        central_count = count_schemes("Central")
        total = count_schemes()

        return (
            f"There are {total} scheme entries in the catalogue: "
            f"{tamil_nadu_count} Tamil Nadu State Scheme entries "
            f"and {central_count} Central Scheme entries."
        )

    if mentions_state:
        count = count_schemes("Tamil Nadu")
        return (
            f"There are {count} Tamil Nadu State Scheme entries "
            "in the catalogue."
        )

    if mentions_central:
        count = count_schemes("Central")
        return (
            f"There are {count} Central Scheme entries "
            "in the catalogue."
        )

    return (
        f"There are {count_schemes()} scheme entries in the catalogue: "
        f"{count_schemes('Tamil Nadu')} Tamil Nadu State Scheme entries "
        f"and {count_schemes('Central')} Central Scheme entries."
    )


def generate_answer(
    question,
    use_vector=True,
    use_graph=True,
    vector_results=None,
    graph_results=None
):
    if is_scheme_count_question(question):
        return answer_scheme_count(question)

    if not use_vector and not use_graph:
        return "Please enable at least one retrieval method."

    context_parts = []

    # Retrieve only when results have not already been supplied.
    if use_vector:
        if vector_results is None:
            vector_results = vector_search(question)

        if vector_results:
            context_parts.append(
                "VECTOR SEARCH RESULTS:\n"
                + "\n\n".join(vector_results)
            )

    if use_graph:
        if graph_results is None:
            graph_results = graph_search(question)

        if graph_results:
            context_parts.append(
                "KNOWLEDGE GRAPH RESULTS:\n"
                + "\n\n".join(graph_results)
            )

    if not context_parts:
        return (
            "I could not find relevant information "
            "in the available scheme catalogue."
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are an assistant that answers questions about
Tamil Nadu agriculture schemes and Central Government schemes.

Answer the user's question using only the context provided below.

Instructions:
- Answer using only the information provided in the context.
- Match related terms, concepts and descriptions even when the
  wording is not an exact match to the user's question.
- For example, "Seed Village Scheme" and "seed village concept"
  may refer to related information in the source.
- Combine relevant information from multiple retrieved passages
  when they describe the same scheme or concept.
- Do not invent scheme details, benefits, eligibility or subsidies.
- Clearly distinguish information explicitly stated in the
  source from information that is not available.
- If the source describes a concept but does not provide a
  complete scheme description, explain what is available and
  mention the limitation.
- Keep answers clear, simple and easy to understand.
- Respond in the same language and writing style used by the user:
  - English question: answer in English.
  - Tamil question: answer in Tamil using Tamil script.
  - Tanglish question: answer in Tanglish using English letters.
  - Mixed Tamil and English question: follow the user's
    predominant language and writing style.
- When translating information from English source documents
  into Tamil or Tanglish, preserve the original meaning.
- Retain official scheme names, abbreviations and technical
  terms where appropriate.
- Distinguish Tamil Nadu State Schemes from Central Schemes.
- Treat historical figures and dates as historical, not current.
- Do not introduce unsupported general information.

Context:
{context}

User question:
{question}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Answer accurately using only the supplied context."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
