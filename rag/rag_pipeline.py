"""
RAG Pipeline - Complete Retrieval Augmented Generation implementation
"""

import os
from typing import List, Tuple, Optional
from langchain_core.documents import Document
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_classic.chains import RetrievalQA

from rag.pdf_loader import PDFProcessor
from rag.vector_store import VectorStore
from rag.embeddings import EmbeddingManager


class RAGPipeline:
    """Complete RAG pipeline for healthcare assistant"""

    def __init__(
        self,
        groq_api_key: str,
        groq_model: Optional[str] = None,
        vectorstore_path: str = "./vectorstore"
    ):
        """Initialize RAG pipeline"""
        self.groq_api_key = groq_api_key
        self.groq_model = groq_model or os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        self.vectorstore_path = vectorstore_path

        # Initialize components
        self.pdf_processor = PDFProcessor(chunk_size=1000, chunk_overlap=200)
        self.vector_store = VectorStore(vectorstore_path=vectorstore_path)
        self.embedding_manager = EmbeddingManager()

        # Initialize LLM
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model=self.groq_model,
            temperature=0.7,
            max_tokens=1024
        )

        # Initialize retriever
        self.retriever = self.vector_store.get_retriever(k=5)
        self.setup_qa_chain()

    def setup_qa_chain(self):
        """Setup RetrievalQA chain"""
        template = """You are a medical knowledge assistant. Answer the healthcare question based on the provided context.
If you don't know the answer, say "I don't have specific information about this in the medical documents."

Context:
{context}

Question: {question}

Provide a helpful and accurate response:"""

        prompt = PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )

        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.retriever,
            return_source_documents=True,
            chain_type_kwargs={"prompt": prompt}
        )

    def upload_and_process_pdf(self, pdf_path: str) -> Tuple[bool, str, int]:
        """Upload and process a PDF file"""
        try:
            # Process PDF
            chunks, chunk_count = self.pdf_processor.process_pdf(pdf_path)

            if not chunks:
                return False, "No content found in PDF", 0

            # Add to vector store
            docs_added = self.vector_store.add_documents(chunks)

            return True, f"Successfully processed PDF with {chunk_count} chunks", chunk_count
        except Exception as e:
            return False, f"Error processing PDF: {str(e)}", 0

    def query(self, query_text: str) -> dict:
        """Query the RAG pipeline"""
        try:
            result = self.qa_chain.invoke({"query": query_text})

            return {
                'success': True,
                'answer': result.get('result', ''),
                'source_documents': result.get('source_documents', []),
                'retrieved_context': self._format_context(result.get('source_documents', []))
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'answer': f"Error processing query: {str(e)}"
            }

    def _format_context(self, documents: List[Document]) -> str:
        """Format retrieved documents as context"""
        if not documents:
            return ""

        context_parts = []
        for doc in documents:
            context_parts.append(doc.page_content)

        return "\n---\n".join(context_parts)

    def search_documents(self, query: str, k: int = 5) -> List[dict]:
        """Search documents without generation"""
        try:
            results = self.vector_store.search_with_metadata(query, k=k)
            return results
        except Exception as e:
            return [{'error': str(e)}]

    def generate_response(
        self,
        query: str,
        context: str = ""
    ) -> str:
        """Generate response using LLM"""
        try:
            if context:
                prompt = f"Context: {context}\n\nQuestion: {query}\n\nAnswer:"
            else:
                prompt = f"Question: {query}\n\nAnswer:"

            message = self.llm.invoke(prompt)
            return message.content
        except Exception as e:
            return f"Error generating response: {str(e)}"

    def get_vectorstore_info(self) -> dict:
        """Get information about vectorstore"""
        return {
            'document_count': self.vector_store.get_document_count(),
            'embedding_model': self.embedding_manager.model_name,
            'embedding_dimension': self.embedding_manager.get_embedding_dimension(),
            'vectorstore_path': self.vectorstore_path
        }

    def clear_vectorstore(self):
        """Clear all documents from vectorstore"""
        try:
            self.vector_store.clear_vectorstore()
            self.vector_store = VectorStore(vectorstore_path=self.vectorstore_path)
            self.retriever = self.vector_store.get_retriever(k=5)
            self.setup_qa_chain()
            return True, "Vectorstore cleared successfully"
        except Exception as e:
            return False, f"Error clearing vectorstore: {str(e)}"
