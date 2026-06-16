import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from backend.rag.vector_store import get_vector_store

def ingest_pdf(file_path: str, filename: str):
    # Load document
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    # Add metadata
    for doc in documents:
        doc.metadata["source"] = filename

    # Split text
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)

    # Store in ChromaDB
    vector_store = get_vector_store()
    vector_store.add_documents(chunks)
    
    return len(chunks)
