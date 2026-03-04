import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions

embedding_model_name = "BAAI/bge-m3"

class ChromaDBManager:
    """Manages connection and querying for ChromaDB."""
    def __init__(self, persist_directory: str = "./chroma_db", collection_name: str = "legal_docs"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        
        self.embedding_function = embedding_functions.DefaultEmbeddingFunction()
        
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            embedding_function=self.embedding_function,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(self, documents: list[str], metadatas: list[dict], ids: list[str]):
        """Adds vectorized documents to the database."""
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

    def query(self, query_text: str, n_results: int = 5) -> dict:
        """Queries the database for most similar context."""
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        return results

db_manager = ChromaDBManager()

def retrieve_context(query: str, top_k: int = 3) -> str:
    """Convenience function to fetch string context for RAG prompts."""
    results = db_manager.query(query, n_results=top_k)
    if not results or not results['documents']:
        return ""
    
    contexts = results['documents'][0]
    return "\n\n".join(contexts)
