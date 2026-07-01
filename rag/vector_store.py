"""
Vector Store module using FAISS
"""

import os
import pickle
from typing import List, Tuple, Optional
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from rag.embeddings import EmbeddingManager


class VectorStore:
    """Manage FAISS vector store for RAG"""

    def __init__(
        self,
        embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2",
        vectorstore_path: str = "./vectorstore"
    ):
        """Initialize vector store"""
        self.embedding_manager = EmbeddingManager(model_name=embedding_model)
        self.vectorstore_path = vectorstore_path
        self.vectorstore: Optional[FAISS] = None
        os.makedirs(vectorstore_path, exist_ok=True)
        self.load_or_create_vectorstore()

    def load_or_create_vectorstore(self):
        """Load existing vectorstore or create new one"""
        try:
            if os.path.exists(os.path.join(self.vectorstore_path, "index.faiss")):
                self.vectorstore = FAISS.load_local(
                    self.vectorstore_path,
                    self.embedding_manager.embeddings
                )
            else:
                # Create empty vectorstore with a dummy document
                dummy_doc = Document(page_content="Healthcare Assistant")
                self.vectorstore = FAISS.from_documents(
                    [dummy_doc],
                    self.embedding_manager.embeddings
                )
        except Exception as e:
            raise Exception(f"Error loading/creating vectorstore: {str(e)}")

    def add_documents(self, documents: List[Document]) -> int:
        """Add documents to vector store"""
        try:
            if not documents:
                return 0

            self.vectorstore.add_documents(documents)
            self.save_vectorstore()
            return len(documents)
        except Exception as e:
            raise Exception(f"Error adding documents to vectorstore: {str(e)}")

    def search(
        self,
        query: str,
        k: int = 5
    ) -> List[Tuple[Document, float]]:
        """Search vector store for similar documents"""
        try:
            results = self.vectorstore.similarity_search_with_score(query, k=k)
            return results
        except Exception as e:
            raise Exception(f"Error searching vectorstore: {str(e)}")

    def search_with_metadata(
        self,
        query: str,
        k: int = 5
    ) -> List[dict]:
        """Search vector store and return with metadata"""
        try:
            results = self.search(query, k=k)
            formatted_results = []

            for doc, score in results:
                formatted_results.append({
                    'content': doc.page_content,
                    'similarity_score': score,
                    'metadata': doc.metadata if hasattr(doc, 'metadata') else {}
                })

            return formatted_results
        except Exception as e:
            raise Exception(f"Error searching with metadata: {str(e)}")

    def get_retriever(self, k: int = 5):
        """Get LangChain retriever from vectorstore"""
        try:
            retriever = self.vectorstore.as_retriever(
                search_kwargs={"k": k}
            )
            return retriever
        except Exception as e:
            raise Exception(f"Error getting retriever: {str(e)}")

    def save_vectorstore(self):
        """Save vectorstore to disk"""
        try:
            self.vectorstore.save_local(self.vectorstore_path)
        except Exception as e:
            raise Exception(f"Error saving vectorstore: {str(e)}")

    def clear_vectorstore(self):
        """Clear vectorstore"""
        try:
            import shutil
            if os.path.exists(self.vectorstore_path):
                shutil.rmtree(self.vectorstore_path)
            os.makedirs(self.vectorstore_path, exist_ok=True)
            self.load_or_create_vectorstore()
        except Exception as e:
            raise Exception(f"Error clearing vectorstore: {str(e)}")

    def get_document_count(self) -> int:
        """Get number of documents in vectorstore"""
        try:
            if hasattr(self.vectorstore, 'index') and hasattr(self.vectorstore.index, 'ntotal'):
                return self.vectorstore.index.ntotal
            return 0
        except Exception as e:
            print(f"Error getting document count: {str(e)}")
            return 0
