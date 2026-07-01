"""
Complete Setup and Installation Guide for Smart Healthcare Assistant
"""

# SETUP INSTRUCTIONS

## System Requirements
- Python 3.8 or higher
- pip package manager
- 4GB RAM minimum
- Windows/Mac/Linux

## Step 1: Install Python Dependencies

Run this command in your project directory:

```bash
pip install -r requirements.txt
```

This installs:
- streamlit==1.28.1
- langchain==0.1.0
- langchain-groq==0.1.0
- groq==0.4.1
- faiss-cpu==1.7.4
- sentence-transformers==2.2.2
- huggingface-hub==0.19.2
- transformers==4.35.0
- pypdf==3.17.1
- python-dotenv==1.0.0
- And more...

## Step 2: Create .env File

Create a `.env` file in the project root with:

```
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-8b-8192
DATABASE_PATH=./database/healthcare.db
VECTORSTORE_PATH=./vectorstore
UPLOADS_PATH=./uploads
```

## Step 3: Create Required Directories

The app will automatically create these, but you can create them manually:

```bash
mkdir uploads
mkdir vectorstore
mkdir database
```

## Step 4: Run the Application

```bash
streamlit run app.py
```

The app will open at: http://localhost:8501

---

# QUICK START

1. Go to Dashboard page
2. Navigate to "Upload PDFs" page
3. Upload a sample medical PDF
4. Go to "Chatbot" page
5. Ask a healthcare question
6. Try "Symptom Checker" to analyze symptoms
7. Try booking an appointment
8. Check "Emergency Alert" for emergency features

---

# TESTING THE APPLICATION

## Test 1: Chatbot Functionality

Steps:
1. Click "Chatbot" in sidebar
2. Enter: "What are the symptoms of diabetes?"
3. Click "Send"

Expected:
- AI responds with diabetes information
- Messages appear in chat history
- Response includes relevant medical information

## Test 2: PDF Upload

Steps:
1. Click "Upload PDFs" in sidebar
2. Download a sample medical PDF
3. Click "Choose a medical PDF file"
4. Select the PDF
5. Wait for processing

Expected:
- File is uploaded successfully
- Shows chunk count
- Document appears in "Uploaded Documents" list
- Vectorstore count increases

## Test 3: Symptom Checker

Steps:
1. Click "Symptom Checker" in sidebar
2. Enter: "I have fever, headache, and body aches for 2 days"
3. Set pain level to 7
4. Click "Analyze Symptoms"

Expected:
- Symptom analysis displayed
- Severity level shown
- Specialist recommendations provided
- Data saved to database

## Test 4: Appointment Booking

Steps:
1. Click "Appointments" in sidebar
2. Enter patient name: "John Doe"
3. Enter reason: "Annual checkup"
4. Select specialty: "General Practice"
5. Choose date and time
6. Click "Book Appointment"

Expected:
- Confirmation message displayed
- Appointment ID generated
- Appointment appears in "My Appointments"
- Cost estimate shown

## Test 5: Emergency Alert

Steps:
1. Click "Emergency Alert" in sidebar
2. Enter: "Chest pain and difficulty breathing"
3. Click "GET EMERGENCY HELP"

Expected:
- Emergency detected
- 911 alert displayed
- Emergency actions listed
- Emergency contacts shown

## Test 6: Chat History

Steps:
1. Go to Chatbot
2. Ask several questions
3. Click "Clear Chat History"

Expected:
- Messages deleted
- Chat history cleared
- Statistics updated

## Test 7: Emergency Keywords

Steps:
1. Go to Emergency Alert
2. Try entering: "severe bleeding from wound"
3. Try entering: "allergic reaction"

Expected:
- Emergency detected for both cases
- Different guidance for each scenario

---

# TROUBLESHOOTING

## Issue: "GROQ_API_KEY not found"
Solution:
- Check .env file exists in project root
- Verify API key is correct
- Restart the app: CTRL+C then run again

## Issue: "No module named 'langchain'"
Solution:
- Run: pip install -r requirements.txt
- Wait for all packages to install
- Restart terminal and app

## Issue: "FAISS index not found"
Solution:
- Upload a PDF first to create vectorstore
- The app creates empty vectorstore automatically
- If error persists, delete vectorstore/ folder and restart

## Issue: "Slow response times"
Solution:
- First run builds embeddings (takes time)
- Subsequent runs are faster
- Reduce chunk size in rag/pdf_loader.py if needed
- Use fewer retrieved documents (k=3 instead of 5)

## Issue: "PDF upload fails"
Solution:
- Check PDF is valid and not corrupted
- Try opening PDF in reader first
- Maximum file size should be 25MB
- Check uploads/ folder has write permissions

## Issue: "Out of memory error"
Solution:
- Reduce FAISS index size
- Process smaller PDFs
- Clear vectorstore and restart
- Reduce transformer model size

## Issue: "Database is locked"
Solution:
- Close other instances of app
- Delete database/healthcare.db
- Restart the app

## Issue: "Port 8501 already in use"
Solution:
- Run: streamlit run app.py --server.port 8502
- Or kill process using port 8501

---

# VERIFICATION CHECKLIST

Before using in production:

✅ Python 3.8+ installed
✅ requirements.txt installed successfully
✅ .env file created with API key
✅ App runs without errors: streamlit run app.py
✅ Dashboard page loads
✅ PDF upload works
✅ Chatbot responds to questions
✅ Symptom checker analyzes symptoms
✅ Appointment booking works
✅ Emergency alert detects symptoms
✅ Chat history saves to database
✅ All pages accessible from sidebar

---

# PERFORMANCE OPTIMIZATION

For faster performance:

1. In rag_pipeline.py, reduce k parameter:
   ```python
   self.retriever = self.vector_store.get_retriever(k=3)
   ```

2. In agents, reduce max_tokens:
   ```python
   temperature=0.5,
   max_tokens=512  # Reduce from 1024
   ```

3. Use CPU-optimized embeddings:
   ```python
   embeddings = HuggingFaceEmbeddings(
       model_name="sentence-transformers/all-MiniLM-L6-v2"  # Smaller model
   )
   ```

---

# CLEANUP

To reset the application:

1. Delete `vectorstore/` folder
2. Delete `database/healthcare.db` file
3. Delete `uploads/` contents
4. Restart: `streamlit run app.py`

---

# NEXT STEPS

1. Test with real medical documents
2. Customize prompt templates in agents
3. Add your own medical data
4. Deploy to cloud (Streamlit Cloud, Heroku, etc.)
5. Integrate with real appointment system
6. Add authentication if needed

---

Questions? Check README.md for more information!
