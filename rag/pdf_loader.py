"""
PDF Loader module for processing medical documents
"""

import os
from typing import List, Tuple
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


class PDFProcessor:
    """Process PDF documents for RAG pipeline"""

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):
        """Initialize PDF processor with text splitting parameters"""
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ".", " ", ""]
        )

    def load_pdf(self, pdf_path: str) -> List[Document]:
        """Load PDF document"""
        try:
            if not os.path.exists(pdf_path):
                raise FileNotFoundError(f"PDF file not found: {pdf_path}")

            loader = PyPDFLoader(pdf_path)
            documents = loader.load()
            return documents
        except Exception as e:
            raise Exception(f"Error loading PDF: {str(e)}")

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into chunks"""
        try:
            chunks = self.text_splitter.split_documents(documents)
            return chunks
        except Exception as e:
            raise Exception(f"Error splitting documents: {str(e)}")

    def process_pdf(self, pdf_path: str) -> Tuple[List[Document], int]:
        """
        Complete PDF processing pipeline
        Returns: (chunks, chunk_count)
        """
        try:
            # Load PDF
            documents = self.load_pdf(pdf_path)

            if not documents:
                raise ValueError("No content found in PDF")

            # Split into chunks
            chunks = self.split_documents(documents)

            return chunks, len(chunks)
        except Exception as e:
            raise Exception(f"Error processing PDF: {str(e)}")

    def process_multiple_pdfs(self, pdf_paths: List[str]) -> Tuple[List[Document], int]:
        """Process multiple PDF documents"""
        all_chunks = []
        total_chunks = 0

        for pdf_path in pdf_paths:
            try:
                chunks, chunk_count = self.process_pdf(pdf_path)
                all_chunks.extend(chunks)
                total_chunks += chunk_count
            except Exception as e:
                print(f"Warning: Could not process {pdf_path}: {str(e)}")
                continue

        return all_chunks, total_chunks

    def get_pdf_info(self, pdf_path: str) -> dict:
        """Get information about PDF file"""
        try:
            documents = self.load_pdf(pdf_path)
            chunks = self.split_documents(documents)

            return {
                'filename': os.path.basename(pdf_path),
                'pages': len(documents),
                'chunks': len(chunks),
                'total_characters': sum(len(doc.page_content) for doc in documents)
            }
        except Exception as e:
            return {'error': str(e)}
