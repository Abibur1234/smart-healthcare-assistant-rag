"""
Configuration & Customization Guide
Smart Healthcare Assistant - Production Configuration
"""

# CONFIGURATION & CUSTOMIZATION GUIDE

## Environment Configuration (.env)

### Required Configuration

```env
# Groq API Configuration
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-8b-8192

# Database Configuration
DATABASE_PATH=./database/healthcare.db

# Vector Store Configuration
VECTORSTORE_PATH=./vectorstore

# Uploads Configuration
UPLOADS_PATH=./uploads
```

### Optional Configuration

Add these for advanced customization:

```env
# Debug Mode
DEBUG=False

# Log Level
LOG_LEVEL=INFO

# Max File Size (MB)
MAX_FILE_SIZE=25

# Embedding Model
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# LLM Parameters
LLM_TEMPERATURE=0.7
LLM_MAX_TOKENS=1024

# RAG Parameters
RAG_CHUNK_SIZE=1000
RAG_CHUNK_OVERLAP=200
RAG_SEARCH_K=5
```

---

## Customizing Prompts

### RAG Pipeline Prompt

**File:** `rag/rag_pipeline.py`

**Location:** `setup_qa_chain()` method

```python
template = """You are a medical knowledge assistant. Answer the healthcare question based on the provided context.
If you don't know the answer, say "I don't have specific information about this in the medical documents."

Context:
{context}

Question: {question}

Provide a helpful and accurate response:"""
```

**Customization:**
```python
# Make it more specific
template = """You are an expert medical advisor specializing in [YOUR SPECIALTY].

Your role:
1. Answer questions based on provided medical documents
2. Be precise and evidence-based
3. Recommend professional medical consultation when needed

Context from Medical Documents:
{context}

Patient Question:
{question}

Your Response:"""
```

### Query Agent Prompt

**File:** `agents/query_agent.py`

**Location:** `analyze_query()` method

Customize intent categories:
```python
# Current categories
- symptom_analysis
- appointment_booking
- general_medical_info
- emergency_check
- medication_info
- treatment_advice

# Add custom categories:
template = template.replace(
    "determine the query type from these categories:",
    "determine the query type from these categories: [ADD YOUR CUSTOM TYPES]"
)
```

---

## Customizing Agents

### 1. Modify Agent Parameters

**Example: Change Symptom Agent Temperature**

```python
# File: agents/symptom_agent.py
# Before:
self.llm = ChatGroq(
    api_key=groq_api_key,
    model=model,
    temperature=0.4,  # ← Change this
    max_tokens=1024
)

# After (More creative):
temperature=0.8  # Increases creativity
# After (More conservative):
temperature=0.2  # More factual
```

### 2. Add Custom Methods to Agents

**Example: Add dietary recommendations**

```python
# File: agents/recommendation_agent.py

def recommend_diet(self, condition: str) -> List[str]:
    """Recommend diet for a condition"""
    prompt = f"""Condition: {condition}
    
    Recommend 5 dietary guidelines for managing this condition."""
    
    response = self.llm.invoke(prompt)
    return [d.strip() for d in response.content.strip().split("\n")]
```

### 3. Customize Emergency Keywords

**File:** `agents/emergency_agent.py`

```python
# Current keywords:
EMERGENCY_KEYWORDS = [
    "chest pain", "severe headache", "difficulty breathing", ...
]

# Add your custom keywords:
EMERGENCY_KEYWORDS = [
    "chest pain", "severe headache", "difficulty breathing",
    "YOUR_CUSTOM_KEYWORD_1", "YOUR_CUSTOM_KEYWORD_2"
]
```

---

## Customizing RAG Pipeline

### 1. Change Chunking Strategy

**File:** `rag/pdf_loader.py`

```python
# Current:
self.text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)

# For detailed content:
self.text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1500,  # Larger chunks
    chunk_overlap=300,  # More overlap
)

# For quick responses:
self.text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,   # Smaller chunks
    chunk_overlap=50,  # Less overlap
)
```

### 2. Change Embedding Model

**File:** `rag/embeddings.py`

```python
# Current:
model_name="sentence-transformers/all-MiniLM-L6-v2"

# For better accuracy (slower):
model_name="sentence-transformers/all-mpnet-base-v2"

# For speed (less accurate):
model_name="sentence-transformers/all-MiniLM-L6-v2"

# For specialized medical terms:
model_name="sentence-transformers/all-minilm-l6-v2"
```

### 3. Change Vector Store Search

**File:** `rag/vector_store.py`

```python
# Current: k=5 documents retrieved
retriever = self.vectorstore.as_retriever(
    search_kwargs={"k": 5}  # Change this
)

# For faster responses:
search_kwargs={"k": 3}

# For more comprehensive:
search_kwargs={"k": 10}
```

---

## Customizing Streamlit UI

### 1. Change Page Title & Icon

**File:** `app.py`, `pages/*.py`

```python
# Change:
st.set_page_config(
    page_title="Smart Healthcare Assistant",  # ← Change title
    page_icon="🏥",  # ← Change icon
    layout="wide"
)

# To:
st.set_page_config(
    page_title="Your Hospital Name - AI Assistant",
    page_icon="⚕️",  # Different emoji
    layout="wide"
)
```

### 2. Customize Colors & Styling

**File:** `app.py`

```python
st.markdown("""
<style>
    .main-header {
        color: #1f77b4;  # ← Change color
        text-align: center;
    }
    .feature-box {
        background-color: #f0f2f6;  # ← Change background
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Use custom colors:
# #1f77b4 = Blue
# #2ca02c = Green
# #ff7f0e = Orange
# #d62728 = Red
```

### 3. Add Custom Sidebar Content

**File:** `app.py`

```python
with st.sidebar:
    # Add custom content
    st.image("your_logo.png", width=100)
    st.markdown("### Your Custom Section")
    st.info("Your custom information")
```

### 4. Customize Appointments Specialties

**File:** `agents/appointment_agent.py`

```python
SPECIALTIES = [
    "General Practice",
    "Cardiology",
    # Add your specialties:
    "YOUR_SPECIALTY_1",
    "YOUR_SPECIALTY_2",
]
```

---

## Database Customization

### 1. Add Custom Table

**File:** `database/database.py`

```python
def init_database(self):
    # Add new table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS custom_table (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            custom_field TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
```

### 2. Add Custom Methods

```python
def add_custom_record(self, session_id: str, field: str) -> int:
    """Add custom record"""
    conn = self.get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO custom_table (session_id, custom_field)
        VALUES (?, ?)
    """, (session_id, field))
    
    conn.commit()
    record_id = cursor.lastrowid
    conn.close()
    return record_id
```

---

## LLM Configuration

### Change LLM Model

**File:** Any agent file

```python
# Current:
self.llm = ChatGroq(
    api_key=groq_api_key,
    model="llama3-8b-8192",  # ← Current model
)

# Other available models (depending on Groq):
# - mixtral-8x7b-32768
# - llama2-70b-4096
# - gemma-7b-it
```

### Adjust Temperature

```python
# Temperature affects creativity vs consistency:
# 0.0 = Deterministic (always same answer)
# 0.5 = Balanced (default)
# 1.0 = Most creative

self.llm = ChatGroq(
    api_key=groq_api_key,
    model="llama3-8b-8192",
    temperature=0.7,  # Adjust 0.0-1.0
    max_tokens=1024   # Adjust response length
)
```

---

## Performance Optimization

### 1. Faster Responses

```python
# In rag_pipeline.py
def setup_qa_chain(self):
    # Reduce k for fewer documents
    self.retriever = self.vector_store.get_retriever(k=3)  # Was 5
    
    # Reduce max_tokens
    # In agents, change max_tokens=512  # Was 1024
```

### 2. Reduce Memory Usage

```python
# Use lighter embedding model
model_name="sentence-transformers/all-MiniLM-L6-v2"  # Smaller

# Reduce chunk size
chunk_size=500  # Was 1000
```

### 3. Better Accuracy

```python
# Use larger model
model_name="sentence-transformers/all-mpnet-base-v2"

# Increase chunk overlap
chunk_overlap=300  # Was 200

# Retrieve more documents
k=7  # Was 5
```

---

## Feature Customization

### 1. Add New Page

Create `pages/new_page.py`:

```python
import streamlit as st

def new_page():
    st.title("My New Page")
    
    st.markdown("---")
    st.write("Your content here")

if __name__ == "__main__":
    new_page()
```

Add to `app.py`:

```python
elif page == "📊 New Feature":
    from pages.new_page import new_page
    new_page()
```

### 2. Add New Agent

Create `agents/new_agent.py`:

```python
from langchain_groq import ChatGroq

class NewAgent:
    def __init__(self, groq_api_key: str):
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model="llama3-8b-8192",
            temperature=0.5,
            max_tokens=512
        )
    
    def your_method(self, input_text: str) -> str:
        """Your custom method"""
        response = self.llm.invoke(input_text)
        return response.content
```

### 3. Add Appointment Cost

**File:** `agents/appointment_agent.py`

```python
def get_appointment_cost_estimate(self, specialty: str) -> Dict:
    # Add your custom costs:
    cost_estimates = {
        "Your Specialty": "$YOUR_PRICE",
    }
```

---

## Security Customization

### 1. Add API Authentication

```python
# In app.py
import streamlit as st

# Add this at the top of main()
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

password = st.sidebar.text_input("Enter password:", type="password")
if password == "your_secure_password":  # Change this!
    st.session_state.authenticated = True

if not st.session_state.authenticated:
    st.error("Please enter password")
    st.stop()
```

### 2. Rate Limiting

```python
# In app.py
from datetime import datetime, timedelta

if "query_times" not in st.session_state:
    st.session_state.query_times = []

# Check rate limit
now = datetime.now()
recent_queries = [t for t in st.session_state.query_times 
                   if now - t < timedelta(minutes=1)]

if len(recent_queries) > 10:  # Max 10 queries per minute
    st.error("Rate limit exceeded. Try again later.")
    st.stop()
```

---

## Logging Configuration

### Add Logging

```python
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Use in code:
logger.info("User asked: " + query)
logger.error("Error occurred: " + error)
```

---

## Monitoring & Analytics

### Track User Interactions

```python
# In database.py, add analytics table:
def init_database(self):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analytics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT,
            event_type TEXT,  -- 'query', 'upload', 'symptom', etc
            event_data TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
```

---

## Integration Examples

### 1. Real Doctor Integration

```python
# Placeholder for real doctor API
def book_with_real_doctor(self, appointment: Dict):
    # Integrate with real doctor booking system
    # Example: API call to doctor scheduling system
    pass
```

### 2. External EHR Integration

```python
# Connect to Electronic Health Records
def get_patient_history(self, patient_id: str):
    # Fetch from EHR system
    pass
```

### 3. SMS Notifications

```python
# Send appointment reminders
from twilio.rest import Client

def send_sms_reminder(phone: str, appointment: Dict):
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    message = client.messages.create(
        to=phone,
        from_=TWILIO_PHONE,
        body=f"Appointment reminder: {appointment['date']} at {appointment['time']}"
    )
```

---

## Testing Custom Changes

### Quick Test Template

```python
# test_custom.py
def test_custom_agent():
    agent = YourCustomAgent(groq_api_key="...")
    result = agent.your_method("test input")
    assert result is not None
    print("✅ Test passed!")

if __name__ == "__main__":
    test_custom_agent()
```

---

## Common Customizations Checklist

- [ ] Customize prompts
- [ ] Change colors
- [ ] Add specialties
- [ ] Adjust temperatures
- [ ] Change models
- [ ] Add logging
- [ ] Add authentication
- [ ] Add rate limiting
- [ ] Integrate with external services
- [ ] Add monitoring

---

## Deployment Customization

### Docker Environment Variables

```dockerfile
ENV GROQ_API_KEY=${GROQ_API_KEY}
ENV GROQ_MODEL=llama3-8b-8192
ENV DEBUG=False
```

### CI/CD Pipeline

```yaml
# .github/workflows/deploy.yml
name: Deploy
on: [push]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Production
        run: |
          pip install -r requirements.txt
          streamlit run app.py
```

---

## Troubleshooting Customizations

### Issue: Custom code not loading
**Solution:** Restart Streamlit with: `streamlit run app.py`

### Issue: Import errors after customization
**Solution:** Check file paths and imports

### Issue: Changes not reflecting
**Solution:** Clear Streamlit cache: `streamlit cache clear`

---

## Best Practices for Customization

1. ✅ Always backup original files
2. ✅ Test changes locally first
3. ✅ Use version control (Git)
4. ✅ Document all changes
5. ✅ Keep sensitive data in .env
6. ✅ Don't modify core logic unnecessarily
7. ✅ Add error handling for new features
8. ✅ Test with real data

---

## Support for Customizations

For help with customizations:
1. Review original code structure
2. Check documentation
3. Test incrementally
4. Keep backups
5. Use version control

---

**Last Updated:** 2024
**Status:** Ready for Customization ✅

Happy Customizing! 🚀
