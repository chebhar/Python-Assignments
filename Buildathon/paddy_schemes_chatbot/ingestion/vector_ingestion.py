
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "schemes.md"
VECTOR_DB_PATH = BASE_DIR / "vector_store"

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Check API key
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in .env file")


def create_vector_store():

    print("Loading Markdown document...")

    if not DATA_FILE.exists():
        raise FileNotFoundError(f"File not found: {DATA_FILE}")

    loader = TextLoader(
        str(DATA_FILE),
        encoding="utf-8"
    )

    documents = loader.load()

    print(f"Documents loaded: {len(documents)}")

    # Split document into smaller chunks
    print("\nSplitting document into chunks...")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Total chunks created: {len(chunks)}")

    if not chunks:
        raise ValueError("No text chunks were created.")

    # Generate embeddings
    print("\nGenerating embeddings...")

    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    # Create FAISS vector store
    print("\nCreating FAISS vector store...")

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    # Save vector store locally
    vector_store.save_local(str(VECTOR_DB_PATH))

    print("\nVector ingestion completed successfully!")
    print(f"Total vectors stored: {vector_store.index.ntotal}")
    print(f"Vector store location: {VECTOR_DB_PATH}")


if __name__ == "__main__":
    create_vector_store()
