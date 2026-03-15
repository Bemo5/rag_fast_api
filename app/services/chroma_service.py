import chromadb
from app.core.config import settings

_client = chromadb.PersistentClient(path="./chroma_db")
_collection = _client.get_or_create_collection(settings.CHROMA_COLLECTION)


def add(chunks: list[str], embeddings: list[list[float]], metadatas: list[dict]):
    ids = [str(hash(chunk)) for chunk in chunks]
    _collection.add(documents=chunks, embeddings=embeddings, metadatas=metadatas, ids=ids)


def query(embedding: list[float], n_results: int) -> list[str]:
    results = _collection.query(query_embeddings=[embedding], n_results=n_results)
    return results["documents"][0]
