import json

from document_loader import create_documents
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Load scheme data
with open("data/agriculture_scheme_details.json", "r", encoding="utf-8") as file:
    schemes = json.load(file)


# Convert scheme data into LangChain documents
documents = create_documents(schemes)


# Configure the text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)


# Split documents into chunks
chunks = text_splitter.split_documents(documents)


# Execute test code only when this file runs directly
if __name__ == "__main__":

    print("Total original documents:", len(documents))
    print("Total chunks created:", len(chunks))

    print("\nFirst Chunk:")
    print(chunks[0])

    print("\nSecond Chunk:")
    print(chunks[1])