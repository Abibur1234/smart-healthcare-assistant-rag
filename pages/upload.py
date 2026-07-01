"""
Upload Page - PDF Upload and Processing
"""

import streamlit as st
import os
from datetime import datetime
from rag.rag_pipeline import RAGPipeline
from database.database import HealthcareDatabase


def upload_page():
    """PDF Upload Page"""
    st.set_page_config(
        page_title="Upload Medical PDFs",
        page_icon="📄",
        layout="wide"
    )

    st.title("📄 Upload Medical Documents")
    st.markdown("Upload PDF files to build your medical knowledge base")
    st.markdown("---")

    # Initialize session state
    if 'session_id' not in st.session_state:
        st.session_state.session_id = datetime.now().strftime("%Y%m%d%H%M%S")

    # Initialize RAG and Database
    @st.cache_resource
    def init_systems():
        try:
            groq_api_key = os.getenv("GROQ_API_KEY")
            if not groq_api_key:
                raise ValueError("GROQ_API_KEY not found")

            rag = RAGPipeline(groq_api_key=groq_api_key)
            database = HealthcareDatabase()
            return rag, database
        except Exception as e:
            st.error(f"Error initializing: {str(e)}")
            return None, None

    rag, database = init_systems()

    # Create uploads directory
    os.makedirs("./uploads", exist_ok=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📤 Upload PDF")

        uploaded_file = st.file_uploader(
            "Choose a medical PDF file",
            type=["pdf"],
            accept_multiple_files=False
        )

        if uploaded_file is not None:
            try:
                # Save uploaded file
                file_path = os.path.join("./uploads", uploaded_file.name)
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                st.info(f"File saved: {uploaded_file.name}")

                # Process PDF
                with st.spinner("Processing PDF..."):
                    if rag:
                        success, message, chunk_count = rag.upload_and_process_pdf(file_path)

                        if success:
                            st.success(message)

                            # Save to database
                            if database:
                                database.add_document(
                                    filename=uploaded_file.name,
                                    file_path=file_path,
                                    chunks_count=chunk_count
                                )

                            st.balloons()
                        else:
                            st.error(message)
            except Exception as e:
                st.error(f"Error uploading file: {str(e)}")

    with col2:
        st.subheader("📊 Vectorstore Status")

        if rag:
            info = rag.get_vectorstore_info()

            st.metric(
                "Documents in Knowledge Base",
                info['document_count']
            )
            st.metric(
                "Embedding Model",
                info['embedding_model'].split("/")[-1]
            )
            st.metric(
                "Embedding Dimension",
                info['embedding_dimension']
            )

            if st.button("🗑️ Clear Knowledge Base", use_container_width=True):
                with st.spinner("Clearing vectorstore..."):
                    success, message = rag.clear_vectorstore()
                    if success:
                        st.success(message)
                    else:
                        st.error(message)

    st.markdown("---")
    st.subheader("📋 Uploaded Documents")

    if database:
        documents = database.get_documents()

        if documents:
            for doc in documents:
                with st.expander(f"📄 {doc['filename']}"):
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Chunks", doc['chunks_count'])
                    with col2:
                        st.metric("Upload Date", doc['upload_date'][:10])
                    with col3:
                        st.metric("Status", "Processed" if doc['embeddings_generated'] else "Processing")
        else:
            st.info("No documents uploaded yet. Upload a PDF to get started!")

    st.markdown("---")
    st.subheader("ℹ️ Upload Guidelines")

    st.info("""
    ✅ **Supported Formats:** PDF only
    
    ✅ **Recommended Content:**
    - Medical textbooks
    - Clinical guidelines
    - Health articles
    - Research papers
    
    ✅ **File Size:** Up to 25 MB
    
    ✅ **Processing:** Automatic chunking and embedding
    
    **The uploaded documents will be used to answer your healthcare questions!**
    """)


if __name__ == "__main__":
    upload_page()
