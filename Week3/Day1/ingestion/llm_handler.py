
from langchain_openai import ChatOpenAI
from context_builder import build_context


# Initialize the LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


def generate_answer(query):

    # Step 1: Retrieve relevant context
    context = build_context(
        query=query,
        graph_search_term="Farmers"
    )

    # Step 2: Prepare the prompt
    prompt = f"""
You are an assistant that answers questions about
Tamil Nadu Government Agriculture Schemes.

Use only the information provided in the context below.

Instructions:
1. Answer using the retrieved scheme information.
2. Do not invent scheme details or eligibility conditions.
3. If the answer is not available in the context,
   clearly say that the information was not found.
4. Present the answer in simple and clear language.
5. Mention the scheme name wherever possible.
6. Include only schemes that are relevant to the user's question.
7. Do not combine eligibility criteria from different schemes.
8. Include subsidy amounts only when explicitly available in the context.
9. Do not infer missing subsidy amounts or eligibility conditions.
10. If scheme information is incomplete, clearly mention that.
11. Avoid listing the same scheme more than once.
12. If the user asks a question in Tamil, respond in Tamil.
13. If the user asks in English, respond in English.
14. Preserve scheme names and subsidy details accurately while responding in Tamil.

Context:
{context}

User Question:
{query}

Answer:
"""

    # Step 3: Send the prompt to the LLM
    response = llm.invoke(prompt)

    return response.content


if __name__ == "__main__":

    question = "Which schemes provide financial assistance to farmers?"

    answer = generate_answer(question)

    print("\nCHATBOT ANSWER")
    print("=" * 60)
    print(answer)
