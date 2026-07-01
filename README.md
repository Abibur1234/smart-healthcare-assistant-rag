# 🏥 Smart Healthcare Assistant Using RAG and Agentic AI

A comprehensive production-ready AI-powered healthcare application that combines Retrieval Augmented Generation (RAG) and multi-agent AI to provide intelligent medical assistance.

## ✨ Features

### 1. **RAG-based Healthcare Chatbot**
- Ask medical questions and get instant answers
- Retrieves information from uploaded medical documents
- Powered by Groq LLM (llama3-8b-8192)
- Context-aware responses with source documents

### 2. **Multi-Agent AI System**
- **Query Agent**: Analyzes user intent and routes queries
- **Retrieval Agent**: Finds and ranks relevant medical information
- **Symptom Agent**: Analyzes symptoms and provides guidance
- **Recommendation Agent**: Generates personalized healthcare recommendations
- **Emergency Agent**: Detects emergency symptoms instantly
- **Appointment Agent**: Manages medical appointment bookings

### 3. **Document Management**
- Upload medical PDFs
- Automatic text extraction and chunking
- FAISS vector store for fast semantic search
- HuggingFace embeddings for medical content

### 4. **Symptom Checker**
- Detailed symptom analysis
- Severity assessment
- Specialist recommendations
- Diagnostic suggestions
- First aid advice

### 5. **Appointment Booking**
- Schedule appointments with doctors
- View appointment history
- Reschedule or cancel appointments
- Cost estimates by specialty
- Available time slots

### 6. **Emergency Alert System**
- Instant emergency symptom detection
- Emergency action steps
- First aid guidance
- Emergency contacts (911, Poison Control, Crisis Line)
- Real-time urgency assessment

### 7. **Chat History & Data Persistence**
- SQLite database for chat history
- Symptom analysis history
- Appointment management
- Session-based tracking

### 8. **Professional Streamlit UI**
- Sidebar navigation
- Clean, responsive design
- Real-time updates
- Loading indicators
- Success/error alerts

## 🛠️ Technology Stack

### Frontend
- **Streamlit** - Interactive web interface

### Backend
- **Python** - Core language
- **LangChain** - RAG framework
- **LangChain-Groq** - LLM integration

### AI/ML
- **Groq API** - LLM (llama3-8b-8192)
- **HuggingFace** - Embeddings (sentence-transformers)
- **FAISS** - Vector database
- **PyPDF** - PDF processing

### Database
- **SQLite** - Local database

## 📁 Project Structure

```
project/
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables
├── README.md                      # Documentation
│
├── agents/                        # AI Agents
│   ├── query_agent.py            # Query understanding
│   ├── retrieval_agent.py        # Document retrieval
│   ├── symptom_agent.py          # Symptom analysis
│   ├── recommendation_agent.py   # Recommendations
│   ├── emergency_agent.py        # Emergency detection
│   └── appointment_agent.py      # Appointment management
│
├── rag/                          # RAG Pipeline
│   ├── pdf_loader.py             # PDF processing
│   ├── embeddings.py             # Embedding generation
│   ├── vector_store.py           # FAISS integration
│   └── rag_pipeline.py           # Complete RAG workflow
│
├── database/                     # Database
│   └── database.py               # SQLite operations
│
├── pages/                        # Streamlit Pages
│   ├── chatbot.py               # Chatbot interface
│   ├── upload.py                # PDF upload
│   ├── symptom_checker.py       # Symptom analysis
│   └── appointments.py          # Appointment booking
│
├── uploads/                     # Uploaded PDFs
├── vectorstore/                 # FAISS vector store
└── assets/                      # Assets folder
```

## 🚀 Installation & Setup

### 1. Prerequisites
- Python 3.8+
- Groq API Key
- pip package manager

### 2. Clone/Setup Project
```bash
# Navigate to project directory
cd "Smart Healthcare Assistant Using RAG"
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Create `.env` file with your Groq API key:
```
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-8b-8192
DATABASE_PATH=./database/healthcare.db
VECTORSTORE_PATH=./vectorstore
UPLOADS_PATH=./uploads
```

### 5. Run Application
```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`

## 📖 Usage Guide

### 1. Upload Medical Documents
- Navigate to "Upload PDFs" page
- Upload medical documents (PDF format)
- System automatically processes and creates embeddings
- Documents are stored in FAISS vector store

### 2. Use Healthcare Chatbot
- Go to "Chatbot" page
- Ask healthcare questions
- Get AI-powered answers with referenced sources
- View chat history

### 3. Check Symptoms
- Navigate to "Symptom Checker"
- Describe your symptoms
- Get severity assessment
- Receive specialist recommendations
- View diagnostic suggestions

### 4. Book Appointments
- Go to "Appointments" page
- Select specialty
- Choose date and time
- Get confirmation with appointment ID
- View appointment history

### 5. Emergency Assistance
- Go to "Emergency Alert" page
- Describe emergency situation
- Get immediate action steps
- Access emergency contacts

## 🧠 How RAG Works

1. **Document Upload**
   - PDF uploaded and processed
   - Text extracted and chunked

2. **Embedding Generation**
   - Text chunks converted to embeddings
   - HuggingFace sentence-transformers used

3. **Vector Storage**
   - Embeddings stored in FAISS
   - Indexed for fast retrieval

4. **Query Processing**
   - User query embedded
   - Semantic search in FAISS
   - Top-K relevant documents retrieved

5. **Response Generation**
   - Retrieved context combined with query
   - Groq LLM generates response
   - Sources referenced

## 🤖 Multi-Agent System

### Query Agent
- Analyzes user intent
- Routes queries to appropriate agents
- Extracts medical entities
- Generates clarifying questions

### Retrieval Agent
- Evaluates document relevance
- Ranks documents by similarity
- Expands queries for better retrieval
- Validates medical context

### Symptom Agent
- Analyzes patient symptoms
- Categorizes by body system
- Assesses severity
- Suggests diagnostics

### Recommendation Agent
- Generates medical recommendations
- Suggests specialists
- Recommends lifestyle changes
- Provides medication information

### Emergency Agent
- Detects emergency keywords
- Assesses urgency levels
- Provides first aid instructions
- Suggests immediate actions

### Appointment Agent
- Manages appointment bookings
- Suggests appropriate specialists
- Provides available slots
- Handles rescheduling/cancellation

## 🗄️ Database Schema

### chat_history
- id, session_id, user_message, assistant_response
- timestamp, query_type, retrieved_context

### appointments
- id, session_id, patient_name, appointment_date
- appointment_time, doctor_specialty, reason, status, created_at

### medical_documents
- id, filename, file_path, upload_date
- chunks_count, embeddings_generated

### symptom_analysis
- id, session_id, symptoms, analysis
- recommendations, emergency_detected, created_at

## ⚡ API Integration

### Groq API Configuration
```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    api_key=groq_api_key,
    model="llama3-8b-8192",
    temperature=0.7,
    max_tokens=1024
)
```

## 🔧 Configuration

### LangChain RAG Components
```python
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA

# Text Splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

# RetrievalQA Chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever
)
```

### HuggingFace Embeddings
```python
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

### FAISS Vector Store
```python
from langchain_community.vectorstores import FAISS

vectorstore = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)
```

## 🧪 Testing

### Test Chatbot
1. Open Chatbot page
2. Ask: "What are symptoms of diabetes?"
3. Verify response contains medical information

### Test Symptom Checker
1. Open Symptom Checker
2. Enter: "fever and headache"
3. Verify: severity assessment, specialist suggestions

### Test Appointments
1. Open Appointments page
2. Fill form and book appointment
3. Verify: confirmation ID, appointment details

### Test Emergency
1. Open Emergency Alert
2. Enter: "chest pain and difficulty breathing"
3. Verify: emergency detected, 911 recommendation

## 🐛 Common Errors & Fixes

### Error: GROQ_API_KEY not found
**Solution:** Check .env file has correct API key

### Error: No module named 'langchain_groq'
**Solution:** Run `pip install -r requirements.txt`

### Error: FAISS index not found
**Solution:** Upload PDFs first to create vector store

### Error: Database connection issue
**Solution:** Delete database/healthcare.db and restart app

### Error: PDF upload fails
**Solution:** Ensure PDF is valid and not corrupted

### Error: Out of memory with large PDFs
**Solution:** Reduce chunk_size in pdf_loader.py

## 📊 Performance Tips

1. **Faster Responses**
   - Reduce max_tokens in LLM config
   - Use smaller embeddings model
   - Limit retrieved documents (k=3 instead of 5)

2. **Better Accuracy**
   - Upload more relevant documents
   - Use specific queries
   - Adjust chunk_size and overlap

3. **Reduced Memory**
   - Use `sentence-transformers/all-MiniLM-L6-v2`
   - Process PDFs in batches
   - Clear vectorstore periodically

## 🔒 Security Notes

- API keys stored in .env (never commit!)
- SQLite database is local
- No data sent to external services except Groq
- No authentication required (as specified)
- Input validation for user data

## 🚀 Deployment

### Local Deployment
```bash
streamlit run app.py
```

### Cloud Deployment (Streamlit Cloud)
```bash
git push origin main
# Connect GitHub repo to Streamlit Cloud
# Set GROQ_API_KEY in Streamlit secrets
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py"]
```

## 📚 Future Enhancements

1. **Multi-language Support**
   - Support for multiple languages
   - Translation capabilities

2. **Advanced Features**
   - Real doctor integration
   - Telemedicine support
   - Medicine delivery integration

3. **Analytics**
   - User analytics dashboard
   - Health trends analysis
   - Predictive health insights

4. **Integrations**
   - EHR system integration
   - Lab results integration
   - Insurance verification

5. **Mobile App**
   - Native mobile application
   - Offline support
   - Push notifications

## ⚠️ Medical Disclaimer

**IMPORTANT:** This application is for informational and educational purposes only.

- **NOT a medical diagnosis tool**: Never use as substitute for professional medical advice
- **NOT a treatment guide**: Always consult qualified healthcare professionals
- **Always seek professional help** for medical concerns
- **Emergency situations**: Call 911 immediately for life-threatening emergencies

## 📞 Support & Help

For issues or questions:
1. Check error messages in Streamlit terminal
2. Review troubleshooting section above
3. Check .env configuration
4. Verify API key validity

## 📄 License

This project is provided as-is for educational purposes.

## 👨‍💻 Author

Built with ❤️ for healthcare assistance using AI technology.

---

**Version:** 1.0.0
**Last Updated:** 2024
**Status:** Production Ready ✅

## 🎉 Thank You

Thank you for using Smart Healthcare Assistant! Your health and safety are important to us.

**Remember:** Always consult with healthcare professionals for medical concerns! 🏥
