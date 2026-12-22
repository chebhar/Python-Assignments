from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

# Load API key from .env
load_dotenv()

# Initialize the embedding model
embeddings_model = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


# Run this test only when executing this file directly
if __name__ == "__main__":

    test_embedding = embeddings_model.embed_query(
        "Farmers can receive financial assistance under a government scheme."
    )

    print("Embedding generated successfully!")
    print("Vector dimensions:", len(test_embedding))
    print("First 5 values:", test_embedding[:5])