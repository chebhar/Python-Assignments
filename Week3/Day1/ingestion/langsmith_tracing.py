
import os
from dotenv import load_dotenv
from langsmith import traceable, Client

# Load environment variables first
load_dotenv()

print("Tracing:", os.getenv("LANGSMITH_TRACING"))
print("Project:", os.getenv("LANGSMITH_PROJECT"))
print("API key loaded:", bool(os.getenv("LANGSMITH_API_KEY")))
print("Endpoint:", os.getenv("LANGSMITH_ENDPOINT"))

# Initialize LangSmith client
client = Client()
print("LangSmith client initialized successfully")


@traceable(
    name="TN Scheme RAG - Chatbot Query",
    project_name="TN_Scheme_RAG"
)
def run_traced_query(question):

    print("\nSending question to the chatbot...")

    answer = generate_answer(question)

    return answer


# Import after loading environment variables
from llm_handler import generate_answer


if __name__ == "__main__":

    question = "What subsidies are available for farmers?"

    answer = run_traced_query(question)

    print("\nCHATBOT ANSWER")
    print("=" * 60)
    print(answer)

    # Wait for pending traces to be uploaded
    print("\nUploading traces to LangSmith...")
    client.flush()

    print("Trace upload completed!")
