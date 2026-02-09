"""Shared ChromaDB client: use local ./chroma_db when full chromadb is installed, else HttpClient (chromadb-client + Docker)."""
import os
import chromadb

def _get_chroma_client():
    try:
        return chromadb.PersistentClient(path="./chroma_db")
    except RuntimeError as e:
        if "http-only client mode" in str(e):
            host = os.getenv("CHROMA_HOST", "localhost")
            port = int(os.getenv("CHROMA_PORT", "8001"))
            return chromadb.HttpClient(host=host, port=port)
        raise

chroma_client = _get_chroma_client()
