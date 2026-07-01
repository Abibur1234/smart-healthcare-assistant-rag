"""
Quick Start Guide - Get Up and Running in 5 Minutes!
"""

# QUICK START GUIDE

## What You Need

✅ Python 3.8+
✅ Groq API Key (Provided in .env)
✅ 10 minutes of your time

## Installation (2 minutes)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Troubleshooting:**
- If pip doesn't work: `python -m pip install -r requirements.txt`
- If too slow: Use `pip install -r requirements.txt --no-cache-dir`

### Step 2: Verify .env File

Check that `.env` file exists in your project root with:
```
GROQ_API_KEY=your_groq_api_key_here
```

## Running the App (1 minute)

```bash
streamlit run app.py
```

The app opens automatically at: **http://localhost:8501**

## First 3 Things to Try (2 minutes)

### 1. Upload a Medical Document ✅
- Click "Upload PDFs" in sidebar
- Download sample medical PDF
- Click "Choose file" and select
- Wait for processing (shows progress)

### 2. Ask a Question ✅
- Click "Chatbot"
- Type: "What are symptoms of common cold?"
- Get AI-powered answer

### 3. Check Symptoms ✅
- Click "Symptom Checker"
- Type: "fever and sore throat"
- Get analysis and recommendations

## Key Features Quick Reference

| Feature | Where | What It Does |
|---------|-------|-------------|
| Chatbot | 💬 Sidebar | Ask healthcare questions |
| Symptoms | 🩺 Sidebar | Analyze symptoms |
| Appointments | 📅 Sidebar | Book doctor appointments |
| Upload | 📄 Sidebar | Upload medical PDFs |
| Emergency | 🚨 Sidebar | Get emergency help |

## Common Questions

**Q: How do I get my Groq API key?**
A: Create your own key from Groq Console and set it in `.env`

**Q: Can I use this offline?**
A: No, needs internet for Groq LLM

**Q: How do I upload PDFs?**
A: Click "Upload PDFs" → Choose file → Done!

**Q: Is my data private?**
A: Yes! Data stored locally. Only query sent to Groq

**Q: What if the app crashes?**
A: Run: `streamlit run app.py` again

## Important Reminders ⚠️

🚨 **This is NOT real medical advice**
- Always consult real doctors
- For emergencies, call 911

## Next Steps

1. ✅ Explore all pages
2. ✅ Upload your own documents
3. ✅ Test symptom checker
4. ✅ Try booking appointment
5. ✅ Check emergency features

## Files Overview

```
📁 Project Folder
├── 📄 app.py ..................... Main application (RUN THIS!)
├── 📄 .env ....................... API key configuration
├── 📄 requirements.txt ........... Python dependencies
│
├── 📁 agents/ .................... AI Agents (don't edit)
├── 📁 rag/ ....................... RAG Pipeline (don't edit)
├── 📁 database/ .................. SQLite Database (auto-created)
├── 📁 pages/ ..................... Page files (don't edit)
├── 📁 uploads/ ................... Your PDFs (auto-created)
├── 📁 vectorstore/ .............. AI Embeddings (auto-created)
│
├── 📄 README.md .................. Full Documentation
├── 📄 SETUP_GUIDE.md ............ Detailed Setup
└── 📄 ARCHITECTURE.md ........... System Architecture
```

## Troubleshooting Quick Fixes

### App won't start?
```bash
# Try:
pip install -r requirements.txt
streamlit run app.py
```

### Slow on first run?
- ✅ Normal! Building embeddings takes time
- ✅ Subsequent runs are faster

### PDF won't upload?
- ✅ Check file is valid PDF
- ✅ Try smaller file first
- ✅ Check uploads/ folder exists

### API key error?
- ✅ Check .env file in project root
- ✅ API key should start with `gsk_`

## Performance Tips

💡 For better performance:
1. Keep PDFs under 10MB
2. Ask specific questions
3. Use shorter symptom descriptions
4. Run on machine with 4GB+ RAM

## What's Happening Behind the Scenes?

When you ask a question:
```
1. Your question is analyzed (Query Agent)
2. Similar documents found (Retrieval Agent)
3. Context combined with question
4. Groq AI generates answer
5. Response shown to you
6. Everything saved to database
```

All in about 3-10 seconds! ⚡

## Need Help?

📖 Read: README.md (full documentation)
🔧 Check: SETUP_GUIDE.md (detailed setup)
🏗️ Learn: ARCHITECTURE.md (how it works)

## Success Checklist ✅

- [ ] Python installed
- [ ] dependencies installed
- [ ] .env file exists
- [ ] app runs without errors
- [ ] Chatbot responds
- [ ] Can upload PDFs
- [ ] Emergency detection works
- [ ] Appointments book correctly

## You're Ready! 🎉

Now go explore the Smart Healthcare Assistant!

Start with: `streamlit run app.py`

---

**Tips for Best Experience:**

1. Start simple - ask one question at a time
2. Upload relevant medical documents for better responses
3. Be specific in symptom descriptions
4. Use the same browser session for chat history
5. Test all features to understand capabilities

---

**Questions?** See full documentation in README.md

**Ready?** Type: `streamlit run app.py`

Enjoy! 🏥✨
