"""
Comprehensive Testing Guide for Smart Healthcare Assistant
Run through all tests to ensure everything works correctly
"""

# TESTING GUIDE

## Pre-Testing Checklist

- [ ] Python 3.8+ installed: `python --version`
- [ ] Dependencies installed: `pip list | grep streamlit`
- [ ] .env file exists with GROQ_API_KEY
- [ ] Project directory structure complete
- [ ] No syntax errors: `python -m py_compile app.py`

---

## TEST SUITE 1: INSTALLATION & SETUP

### Test 1.1: Python Version
```bash
python --version
# Expected: Python 3.8.0 or higher
```

### Test 1.2: Virtual Environment (Optional)
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows
```

### Test 1.3: Dependencies Installation
```bash
pip install -r requirements.txt
# Expected: All packages install without errors
```

### Test 1.4: Verify Key Packages
```python
python -c "import streamlit; print(streamlit.__version__)"
python -c "import langchain; print(langchain.__version__)"
python -c "import groq; print(groq.__version__)"
python -c "import faiss; print(faiss.__version__)"
```

### Test 1.5: Environment Variables
```python
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key exists:', bool(os.getenv('GROQ_API_KEY')))"
# Expected: API Key exists: True
```

---

## TEST SUITE 2: APPLICATION STARTUP

### Test 2.1: Start Application
```bash
streamlit run app.py
# Expected: App opens at http://localhost:8501
```

### Test 2.2: Dashboard Page Load
- Open http://localhost:8501
- Expected: Dashboard page loads
- Features: Title visible, statistics shown, tech stack displayed

### Test 2.3: Navigation Works
- Click each page in sidebar:
  - [ ] Dashboard loads
  - [ ] Chatbot loads
  - [ ] Upload PDFs loads
  - [ ] Symptom Checker loads
  - [ ] Appointments loads
  - [ ] Emergency Alert loads
  - [ ] About loads

### Test 2.4: Settings Display
- Click Settings in sidebar
- Expected: API key status shown as "✅ Connected"

---

## TEST SUITE 3: DATABASE FUNCTIONALITY

### Test 3.1: Database Creation
```bash
# Check if database exists after running app
ls -la database/healthcare.db  # Linux/Mac
# or
dir database\healthcare.db  # Windows
# Expected: File exists
```

### Test 3.2: Database Tables
```python
import sqlite3
conn = sqlite3.connect('database/healthcare.db')
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cursor.fetchall())
# Expected: Shows 4 tables (chat_history, appointments, medical_documents, symptom_analysis)
```

### Test 3.3: Chat History Storage
1. Go to Chatbot
2. Ask: "What is diabetes?"
3. Check database:
```python
import sqlite3
conn = sqlite3.connect('database/healthcare.db')
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM chat_history")
count = cursor.fetchone()[0]
print(f"Chat messages: {count}")
# Expected: count >= 1
```

---

## TEST SUITE 4: CHATBOT FUNCTIONALITY

### Test 4.1: Basic Query
1. Navigate to Chatbot
2. Input: "What are the symptoms of hypertension?"
3. Expected: AI response within 5-10 seconds

### Test 4.2: Multiple Messages
1. Ask 3 different questions
2. Check that all messages display
3. Expected: Chat history grows

### Test 4.3: Clear Chat History
1. Ask a question
2. Click "Clear Chat History"
3. Expected: All messages disappear

### Test 4.4: Error Handling
1. Try to chat before uploading any PDF
2. Expected: Still works (no PDFs needed for basic chat)

---

## TEST SUITE 5: PDF UPLOAD & RAG

### Test 5.1: Download Sample PDF
1. Download a medical PDF from internet
2. Or use this test content:
```
Create test.pdf with medical content about:
- Common diseases
- Symptoms
- Treatments
- Medical procedures
```

### Test 5.2: Upload PDF
1. Go to "Upload PDFs" page
2. Click "Choose a medical PDF file"
3. Select test PDF
4. Expected: "Successfully processed PDF" message

### Test 5.3: Vectorstore Creation
1. After upload, check if vectorstore created:
```bash
ls -la vectorstore/  # Linux/Mac
# or
dir vectorstore\  # Windows
# Expected: index.faiss file exists
```

### Test 5.4: Document Appears in List
1. Go to Upload PDFs page
2. Scroll to "Uploaded Documents"
3. Expected: Test PDF appears with chunk count

### Test 5.5: Query Uses Uploaded Document
1. Ask question about content in PDF
2. Expected: Response includes information from PDF

---

## TEST SUITE 6: SYMPTOM CHECKER

### Test 6.1: Basic Symptom Analysis
1. Go to Symptom Checker
2. Enter: "I have a high fever and body aches"
3. Set pain level: 7
4. Click "Analyze Symptoms"
5. Expected:
   - Symptom analysis shown
   - Severity level displayed
   - Specialist recommendations provided

### Test 6.2: Emergency Detection
1. Enter: "Severe chest pain and difficulty breathing"
2. Click "Analyze Symptoms"
3. Expected:
   - Emergency alert shown
   - Red alert displayed
   - Emergency contacts provided

### Test 6.3: Non-Emergency Symptoms
1. Enter: "Mild headache"
2. Click "Analyze Symptoms"
3. Expected:
   - Non-emergency response
   - Standard recommendations

### Test 6.4: Symptom History
1. Analyze 2-3 different symptoms
2. Scroll to "Symptom History"
3. Expected: History shows all analyzed symptoms

---

## TEST SUITE 7: APPOINTMENT BOOKING

### Test 7.1: Successful Booking
1. Go to Appointments page
2. Fill form:
   - Name: John Doe
   - Reason: Annual checkup
   - Specialty: General Practice
   - Date: Choose available date
   - Time: 10:00 AM
3. Click "Book Appointment"
4. Expected: Confirmation displayed with appointment ID

### Test 7.2: Appointment Details
1. Check displayed details:
   - Appointment ID format: APT-YYYYMMDDHHMMSS
   - Patient name shown
   - Date and time correct
   - Specialty shown
3. Expected: All details correct

### Test 7.3: View Appointments
1. Book 2 appointments with different specialties
2. Scroll to "My Appointments"
3. Expected: Both appointments listed

### Test 7.4: Cost Estimation
1. Select different specialties
2. Check cost estimate changes
3. Expected: Different costs for different specialties

### Test 7.5: Future Dates Only
1. Try to book for today's date
2. Expected: Can't select past dates

---

## TEST SUITE 8: EMERGENCY ALERT

### Test 8.1: Emergency Keyword Detection
1. Go to Emergency Alert page
2. Enter: "Severe bleeding"
3. Click "GET EMERGENCY HELP"
4. Expected:
   - "EMERGENCY DETECTED!" alert
   - 911 contact shown
   - Emergency actions listed

### Test 8.2: Multiple Emergency Cases
Test each scenario:
- [ ] "Chest pain" → Emergency detected
- [ ] "Allergic reaction" → Emergency detected
- [ ] "Choking" → Emergency detected
- [ ] "Unconscious" → Emergency detected

### Test 8.3: Non-Emergency in Emergency Page
1. Enter: "Minor cold"
2. Click "GET EMERGENCY HELP"
3. Expected: No emergency alert, standard response

### Test 8.4: Emergency Contacts
1. Emergency alert shown
2. Look for contacts:
   - [ ] 911 number displayed
   - [ ] Poison Control number shown (1-800-222-1222)
   - [ ] Crisis Line number shown (988)

---

## TEST SUITE 9: DATA PERSISTENCE

### Test 9.1: Chat History Persists
1. Ask a question in Chatbot
2. Refresh browser (F5)
3. Expected: Chat history still visible

### Test 9.2: Appointments Persist
1. Book an appointment
2. Refresh browser
3. Expected: Appointment still shows in list

### Test 9.3: Database File Size
```bash
# Check database is growing
ls -lh database/healthcare.db  # Linux/Mac
# Watch file size increase as you use the app
```

### Test 9.4: Multiple Sessions
1. Open app in 2 different browsers
2. Create different sessions
3. Expected: Each session has separate history

---

## TEST SUITE 10: ERROR HANDLING

### Test 10.1: No API Key
1. Temporarily remove GROQ_API_KEY from .env
2. Try to use Chatbot
3. Expected: Clear error message
4. Restore API key

### Test 10.2: Invalid PDF
1. Upload a corrupted PDF
2. Expected: Error message, not crash

### Test 10.3: Missing Uploads Folder
1. Delete uploads/ folder
2. Try to upload PDF
3. Expected: Folder recreated automatically

### Test 10.4: Invalid Dates
1. Go to Appointments
2. Try to select invalid date
3. Expected: Date picker restricts invalid dates

---

## TEST SUITE 11: PERFORMANCE

### Test 11.1: Chatbot Response Time
- Measure time from query to response
- Expected: 3-10 seconds

### Test 11.2: PDF Processing Time
- Upload 5MB PDF
- Expected: Completes in 5-15 seconds

### Test 11.3: Symptom Analysis Time
- Expected: 2-5 seconds for analysis

### Test 11.4: Search Response Time
- Query after PDF upload
- Expected: Search completes in <1 second

---

## TEST SUITE 12: UI/UX

### Test 12.1: Responsive Layout
- Resize browser window
- Expected: UI adapts properly

### Test 12.2: Loading Indicators
- During long operations, expected: spinner shows

### Test 12.3: Success/Error Messages
- Expected: Clear visual feedback

### Test 12.4: Sidebar Navigation
- Expected: All buttons work
- Navigation smooth and fast

---

## TEST SUITE 13: EDGE CASES

### Test 13.1: Empty Input
1. Try to chat with empty message
2. Expected: Warning message

### Test 13.2: Very Long Symptom Description
1. Paste very long text (>1000 chars)
2. Expected: Still processes correctly

### Test 13.3: Special Characters
1. Enter query with special characters: "@#$%"
2. Expected: Handles gracefully

### Test 13.4: Non-English Text (if applicable)
1. Try medical terms from other languages
2. Expected: Processed correctly

---

## TEST SUITE 14: SECURITY

### Test 14.1: No API Key Exposure
- Check browser console (F12)
- Expected: No API key in visible text or logs

### Test 14.2: File Upload Security
- Expected: Only PDFs accepted
- Other file types rejected

### Test 14.3: Database Not Exposed
- Expected: No direct database access from UI
- Database path hidden from users

---

## TEST SUITE 15: INTEGRATION TESTS

### Integration Test 1: Full Workflow
1. Upload PDF → 
2. Ask question about PDF → 
3. Check symptom from answer → 
4. Book appointment → 
5. Check emergency alert
6. Expected: All steps work seamlessly

### Integration Test 2: Multi-User Simulation
1. Open app in 2 browser windows
2. Each does different actions simultaneously
3. Expected: No conflicts, independent sessions

### Integration Test 3: Database Recovery
1. Create data
2. Restart app
3. Expected: Data still exists

---

## FINAL VERIFICATION CHECKLIST

- [ ] App starts without errors
- [ ] All pages load
- [ ] Chatbot responds to queries
- [ ] PDFs can be uploaded
- [ ] Symptoms can be analyzed
- [ ] Appointments can be booked
- [ ] Emergency detection works
- [ ] Chat history persists
- [ ] Database functions properly
- [ ] No sensitive data exposed
- [ ] UI is responsive
- [ ] Performance is acceptable
- [ ] Error handling works
- [ ] All navigation works
- [ ] Statistics display correctly

---

## PERFORMANCE BENCHMARKS

If experiencing slow performance, expected times are:

| Operation | Expected Time |
|-----------|----------------|
| Chatbot response | 3-10s |
| PDF upload | 5-15s |
| Symptom analysis | 2-5s |
| Emergency detection | 1-3s |
| Appointment booking | <1s |
| Page load | <2s |

If slower, check:
1. Internet connection
2. Groq API status
3. System resources
4. Database size

---

## DEBUGGING TIPS

### Enable Debug Mode
```bash
streamlit run app.py --logger.level=debug
```

### Check Logs
```python
# Monitor console output for errors
# Streamlit prints all errors
```

### Database Debug
```python
from database.database import HealthcareDatabase
db = HealthcareDatabase()
print(db.get_stats("test_session"))
```

### RAG Debug
```python
from rag.rag_pipeline import RAGPipeline
rag = RAGPipeline("your_api_key")
print(rag.get_vectorstore_info())
```

---

## SUCCESS INDICATORS

✅ **Success** when:
- All tests pass
- No error messages
- App responsive
- Data persists
- Performance acceptable
- UI looks good

---

## PRODUCTION READINESS CHECKLIST

Before deploying to production:

- [ ] All tests pass
- [ ] Documentation complete
- [ ] API key secured
- [ ] Database backed up
- [ ] Error handling comprehensive
- [ ] Performance optimized
- [ ] Security reviewed
- [ ] Scalability planned
- [ ] Monitoring setup
- [ ] Disaster recovery plan

---

## CONTACT FOR ISSUES

If tests fail:
1. Check error messages in console
2. Review logs
3. Check .env configuration
4. Verify API key
5. Reinstall dependencies
6. Check Python version

---

**Test Status:** Ready for Production ✅

Run: `streamlit run app.py`

Good luck! 🚀
