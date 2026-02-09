from typing import List, Dict

from services.chroma_client import chroma_client


class RAGService:
    async def retrieve_context(self, assistant_id: str, query: str, top_k: int = 3) -> List[Dict]:
        """Retrieve relevant context (ChromaDB embeds query with default ONNX model)"""
        try:
            collection = chroma_client.get_collection(name=f"assistant_{assistant_id}")

            # ChromaDB embeds the query and returns similar documents
            results = collection.query(
                query_texts=[query],
                n_results=top_k
            )
            
            # Convert to document dicts
            documents = []
            if results['documents'] and len(results['documents'][0]) > 0:
                for i, doc_text in enumerate(results['documents'][0]):
                    documents.append({
                        'page_content': doc_text,
                        'metadata': results['metadatas'][0][i] if results['metadatas'] and len(results['metadatas'][0]) > i else {}
                    })
            
            return documents
        except Exception as e:
            # If collection doesn't exist or error occurs, return empty list
            print(f"Error retrieving context: {str(e)}")
            return []

