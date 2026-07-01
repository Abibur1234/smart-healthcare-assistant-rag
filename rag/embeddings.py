"""
Embeddings module using HuggingFace Embeddings
"""

from langchain_community.embeddings import HuggingFaceEmbeddings
from typing import List


class EmbeddingManager:
    """Manage embeddings using HuggingFace"""

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """Initialize embedding manager with HuggingFace model"""
        try:
            self.embeddings = HuggingFaceEmbeddings(
                model_name=model_name,
                model_kwargs={'device': 'cpu'},
                encode_kwargs={'normalize_embeddings': True}
            )
            self.model_name = model_name
        except Exception as e:
            raise Exception(f"Error initializing embeddings: {str(e)}")

    def embed_text(self, text: str) -> List[float]:
        """Generate embedding for a single text"""
        try:
            embedding = self.embeddings.embed_query(text)
            return embedding
        except Exception as e:
            raise Exception(f"Error embedding text: {str(e)}")

    def embed_documents(self, documents: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple documents"""
        try:
            embeddings = self.embeddings.embed_documents(documents)
            return embeddings
        except Exception as e:
            raise Exception(f"Error embedding documents: {str(e)}")

    def get_embedding_dimension(self) -> int:
        """Get dimension of embeddings"""
        try:
            sample_embedding = self.embed_text("test")
            return len(sample_embedding)
        except Exception as e:
            raise Exception(f"Error getting embedding dimension: {str(e)}")

    def get_model_info(self) -> dict:
        """Get information about the embedding model"""
        return {
            'model_name': self.model_name,
            'embedding_dim': self.get_embedding_dimension()
        }
