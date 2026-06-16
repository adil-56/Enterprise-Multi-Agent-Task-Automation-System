from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
import chromadb
from backend.core.config import settings

def get_chroma_client():
    return chromadb.HttpClient(host=settings.CHROMA_HOST, port=settings.CHROMA_PORT)

def get_vector_store():
    client = get_chroma_client()
    embeddings = OpenAIEmbeddings(openai_api_key=settings.OPENAI_API_KEY)
    
    vector_store = Chroma(
        client=client,
        collection_name="enterprise_knowledge_base",
        embedding_function=embeddings
    )
    return vector_store
