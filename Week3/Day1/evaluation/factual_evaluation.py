import sys
import json
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(project_root / "ingestion"))

from guardrails_handler import guarded_answer
from context_builder import build_context
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


def evaluate_answer(question, context, answer):

    evaluation_prompt = f"""
You are evaluating a Tamil Nadu Agriculture Schemes RAG chatbot.

Compare the chatbot answer with the supplied reference context.

Question:
{question}

Reference context:
{context}

Chatbot answer:
{answer}

Evaluate these criteria:

1. Groundedness:
Are the factual claims in the answer supported by the reference context?

2. Relevance:
Does the answer address the user's question?

3. Unsupported claims:
Does the answer include details, amounts, eligibility conditions,
or scheme information not supported by the context?

Return ONLY valid JSON in this format:

{{
    "groundedness": "PASS or FAIL",
    "relevance": "PASS or FAIL",
    "unsupported_claims": "NONE or describe the unsupported claims",
    "reason": "Brief explanation"
}}
"""

    response = llm.invoke(evaluation_prompt)

    return response.content


if __name__ == "__main__":

    questions = [
        "What subsidies are available for farmers?",
        "Which schemes support seed production?",
        "How can farmers apply for agricultural assistance?"
    ]

    for index, question in enumerate(questions, start=1):

        print(f"\nEvaluation {index}: {question}")

        context = build_context(question)
        answer = guarded_answer(question)

        evaluation = evaluate_answer(
            question,
            context,
            answer
        )

        print("Chatbot answer:")
        print(answer)

        print("\nFactual evaluation:")
        print(evaluation)