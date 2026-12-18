
import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS

# Load API key
load_dotenv()

st.title("Multi-PDF RAG Application")

# Upload multiple PDFs
files = st.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

# Index uploaded PDFs
if files and "store" not in st.session_state:

    chunks = []

    for f in files:

        with tempfile.NamedTemporaryFile(
            delete=False, suffix=".pdf"
        ) as tmp:
            tmp.write(f.getvalue())
            tmp_path = tmp.name

        loader = PyPDFLoader(tmp_path)
        pages = loader.load()

        # Preserve original PDF filename
        for page in pages:
            page.metadata["source"] = f.name

        os.unlink(tmp_path)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        split_docs = splitter.split_documents(pages)
        chunks.extend(split_docs)

    # Create FAISS vector store
    embeddings = OpenAIEmbeddings()

    st.session_state.store = FAISS.from_documents(
        chunks, embeddings
    )

    st.success(f"Indexed {len(chunks)} chunks")

# Ask questions
if "store" in st.session_state:

    question = st.text_input("Ask your question")

    if question:

        docs = st.session_state.store.as_retriever().invoke(question)

        # Generate answer using LLM
        context = "\n\n".join(
            d.page_content for d in docs
        )

        llm = ChatOpenAI(model="gpt-4o-mini")

        prompt = f"""
        Answer the question using only the context below.
        If the answer is not available, say so.

        Context:
        {context}

        Question:
        {question}
        """

        response = llm.invoke(prompt)

        st.subheader("Answer")
        st.write(response.content)

        # Display sources
        st.subheader("Sources")

        for d in docs:
            st.caption(
                f"{d.metadata['source']} - "
                f"Page {d.metadata['page'] + 1}"
            )
