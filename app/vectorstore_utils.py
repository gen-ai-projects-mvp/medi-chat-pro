from langchain_qdrant import QdrantVectorStore
from langchain_community.embeddings import HuggingFaceEmbeddings
from typing import List
from .config import QDRANT_URL, QDRANT_API_KEY

embeddings = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-mpnet-base-v2")

def create_qdrant_index(texts: List[str]):
    return QdrantVectorStore.from_texts(
        texts, 
        embeddings, 
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
        collection_name="medical_docs"
    )


def retrive_relevant_docs(vectorstore: QdrantVectorStore, query: str, k: int = 4):
    return vectorstore.similarity_search(query, k=k)


