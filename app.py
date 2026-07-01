"""
Smart Healthcare Assistant Using RAG and Agentic AI
Main Streamlit Application
"""

import streamlit as st
import os
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Set page config
st.set_page_config(
    page_title="Smart Healthcare Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        color: #60a5fa;
        text-align: center;
        padding: 20px;
    }
    .feature-box {
        background-color: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 24px;
        border-radius: 12px;
        margin: 10px 0;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        height: 100%;
    }
    .feature-box:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 20px rgba(0, 0, 0, 0.2);
        background-color: rgba(255, 255, 255, 0.07);
        border-color: rgba(96, 165, 250, 0.4);
    }
    .feature-box h3 {
        color: #60a5fa !important;
        margin-top: 0 !important;
        margin-bottom: 12px !important;
        font-size: 1.25rem !important;
        font-weight: 600 !important;
    }
    .feature-box p {
        color: #94a3b8 !important;
        margin-bottom: 0 !important;
        font-size: 0.95rem !important;
        line-height: 1.6 !important;
    }
    .emergency-alert {
        background-color: rgba(239, 68, 68, 0.1);
        border: 1px solid rgba(239, 68, 68, 0.3);
        color: #fca5a5;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)


def main():
    """Main application"""

    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/color/96/000000/hospital.png", width=100)
        st.markdown("<h1 style='text-align: center'>🏥 Healthcare AI</h1>", unsafe_allow_html=True)
        st.markdown("---")

        # Navigation
        page = st.radio(
            "📍 Navigation",
            [
                "Dashboard",
                "💬 Chatbot",
                "📄 Upload PDFs",
                "🩺 Symptom Checker",
                "📅 Appointments",
                "🚨 Emergency Alert",
                "ℹ️ About"
            ],
            label_visibility="collapsed"
        )

        st.markdown("---")

        # Settings
        with st.expander("⚙️ Settings"):
            st.subheader("Application Settings")

            api_key_display = os.getenv("GROQ_API_KEY")
            if api_key_display:
                st.success("✅ Groq API Key: Connected")
            else:
                st.error("❌ Groq API Key: Not found")

            model_name = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
            st.info(f"🤖 Model: {model_name}")

        st.markdown("---")

        # Footer
        st.markdown("""
        <div style='text-align: center; color: gray; font-size: 12px; margin-top: 30px;'>
            <p>🏥 Smart Healthcare Assistant</p>
            <p>Powered by RAG & Agentic AI</p>
            <p>Made with ❤️ for healthcare</p>
        </div>
        """, unsafe_allow_html=True)

    # Page routing
    if page == "Dashboard":
        dashboard_page()
    elif page == "💬 Chatbot":
        from pages.chatbot import chatbot_page
        chatbot_page()
    elif page == "📄 Upload PDFs":
        from pages.upload import upload_page
        upload_page()
    elif page == "🩺 Symptom Checker":
        from pages.symptom_checker import symptom_checker_page
        symptom_checker_page()
    elif page == "📅 Appointments":
        from pages.appointments import appointments_page
        appointments_page()
    elif page == "🚨 Emergency Alert":
        emergency_page()
    elif page == "ℹ️ About":
        about_page()


def dashboard_page():
    """Dashboard Page"""
    st.title("🏥 Smart Healthcare Assistant Dashboard")
    st.markdown("Welcome to your AI-powered healthcare companion!")
    st.markdown("---")

    # Key Features
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class='feature-box'>
            <h3>💬 AI Chatbot</h3>
            <p>Ask healthcare questions and get instant answers powered by RAG</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='feature-box'>
            <h3>🩺 Symptom Checker</h3>
            <p>Analyze symptoms and get medical guidance</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='feature-box'>
            <h3>📅 Appointments</h3>
            <p>Book and manage medical appointments</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class='feature-box'>
            <h3>📄 PDF Upload</h3>
            <p>Upload medical documents to build knowledge base</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='feature-box'>
            <h3>🧠 Multi-Agent AI</h3>
            <p>Specialized agents for different healthcare tasks</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='feature-box'>
            <h3>🚨 Emergency Alert</h3>
            <p>Instant emergency detection and guidance</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Quick Stats
    st.subheader("📊 Quick Statistics")

    try:
        from database.database import HealthcareDatabase
        db = HealthcareDatabase()

        if 'session_id' not in st.session_state:
            st.session_state.session_id = datetime.now().strftime("%Y%m%d%H%M%S")

        stats = db.get_stats(st.session_state.session_id)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Chat Messages", stats.get('chat_messages', 0))

        with col2:
            st.metric("Appointments", stats.get('appointments', 0))

        with col3:
            st.metric("Symptom Analyses", stats.get('symptom_analyses', 0))

    except Exception as e:
        st.warning(f"Could not load statistics: {str(e)}")

    st.markdown("---")

    # Tech Stack
    st.subheader("🛠️ Technology Stack")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **Frontend:**
        - Streamlit
        
        **Backend:**
        - Python
        
        **Database:**
        - SQLite
        """)

    with col2:
        st.markdown("""
        **LLM:**
        - Groq API (llama-3.1-8b-instant)
        
        **RAG Components:**
        - LangChain
        - FAISS
        - HuggingFace Embeddings
        
        **PDF Processing:**
        - PyPDF
        """)

    st.markdown("---")

    # Quick Guide
    st.subheader("🚀 Quick Start Guide")

    st.markdown("""
    1. **Upload Medical Documents**: Go to Upload PDFs page and upload medical documents
    2. **Ask Questions**: Use the Chatbot to ask healthcare questions
    3. **Check Symptoms**: Use Symptom Checker to analyze your symptoms
    4. **Book Appointments**: Schedule appointments with doctors
    5. **Emergency Help**: Use Emergency Alert for immediate assistance
    """)


def emergency_page():
    """Emergency Alert Page"""
    st.set_page_config(
        page_title="Emergency Alert",
        page_icon="🚨",
        layout="wide"
    )

    st.title("🚨 Emergency Alert Panel")
    st.markdown("Immediate Medical Assistance")
    st.markdown("---")

    try:
        from agents.emergency_agent import EmergencyAgent
        import os

        groq_api_key = os.getenv("GROQ_API_KEY")
        emergency_agent = EmergencyAgent(groq_api_key)

        # Emergency situation input
        st.markdown("""
        <div class='emergency-alert'>
            <h2>⚠️ EMERGENCY ASSISTANCE</h2>
            <p>If this is a life-threatening emergency, call 911 immediately!</p>
        </div>
        """, unsafe_allow_html=True)

        emergency_situation = st.text_area(
            "Describe the emergency situation:",
            placeholder="Describe what is happening...",
            height=150
        )

        if st.button("🆘 GET EMERGENCY HELP", use_container_width=True):
            if emergency_situation.strip():
                with st.spinner("Processing emergency..."):
                    # Check if emergency
                    emergency_check = emergency_agent.detect_emergency(emergency_situation)

                    if emergency_check['is_emergency'] or emergency_agent.is_life_threatening(emergency_situation):
                        st.error("🚨 LIFE-THREATENING EMERGENCY DETECTED!")

                        # Get emergency contacts
                        contacts = emergency_agent.contact_emergency_services()

                        st.markdown("""
                        ### 📞 EMERGENCY CONTACTS
                        """)

                        col1, col2, col3 = st.columns(3)

                        with col1:
                            st.error(f"### {contacts['emergency_number']}\nEmergency Services")

                        with col2:
                            st.warning(f"### {contacts['poison_control']}\nPoison Control")

                        with col3:
                            st.info(f"### {contacts['crisis_line']}\nCrisis Line")

                        # Get immediate actions
                        st.markdown("---")
                        st.markdown("### 🚑 IMMEDIATE ACTIONS:")

                        actions = emergency_agent.get_emergency_actions(emergency_situation)
                        for i, action in enumerate(actions, 1):
                            st.markdown(f"**{i}. {action}**")

                        # Get first aid
                        st.markdown("---")
                        st.markdown("### 🩹 FIRST AID GUIDANCE:")

                        first_aid = emergency_agent.emergency_first_aid(emergency_situation)
                        st.warning(first_aid)
                    else:
                        st.info("This does not appear to be a life-threatening emergency.")
                        st.markdown("However, if you're experiencing severe symptoms, please seek medical attention.")
            else:
                st.warning("Please describe the emergency situation!")

        st.markdown("---")
        st.markdown("""
        ⚠️ **IMPORTANT:**
        - This tool provides emergency guidance only
        - Always call 911 for life-threatening emergencies
        - This is NOT a substitute for professional medical care
        - In case of doubt, seek professional help immediately
        """)

    except Exception as e:
        st.error(f"Error initializing emergency assistant: {str(e)}")


def about_page():
    """About Page"""
    st.title("ℹ️ About Smart Healthcare Assistant")
    st.markdown("---")

    st.markdown("""
    ## 🏥 Smart Healthcare Assistant Using RAG and Agentic AI

    A comprehensive AI-powered healthcare application that combines Retrieval Augmented Generation (RAG)
    and multi-agent AI to provide intelligent medical assistance.

    ### ✨ Features

    **1. RAG-based Chatbot**
    - Ask healthcare questions
    - Get answers from your medical knowledge base
    - Instant responses powered by LangChain & Groq

    **2. Multi-Agent AI System**
    - Query Agent: Understands user intent
    - Retrieval Agent: Finds relevant information
    - Symptom Agent: Analyzes symptoms
    - Recommendation Agent: Provides medical guidance
    - Emergency Agent: Detects urgent situations
    - Appointment Agent: Manages bookings

    **3. Document Management**
    - Upload medical PDFs
    - Automatic text extraction and chunking
    - FAISS vector store for fast retrieval
    - HuggingFace embeddings

    **4. Symptom Checker**
    - Describe symptoms
    - Get analysis and recommendations
    - Specialist suggestions
    - Severity assessment

    **5. Appointment Booking**
    - Schedule appointments
    - View appointment history
    - Reschedule or cancel

    **6. Emergency Alert System**
    - Instant emergency detection
    - First aid guidance
    - Emergency contacts
    - Immediate action steps

    ### 🛠️ Technology Stack

    **Frontend:** Streamlit
    **Backend:** Python
    **LLM:** Groq API (llama-3.1-8b-instant)
    **RAG Framework:** LangChain
    **Vector Database:** FAISS
    **Embeddings:** HuggingFace (sentence-transformers)
    **Database:** SQLite
    **PDF Processing:** PyPDF

    ### 🚀 Getting Started

    1. Install dependencies: `pip install -r requirements.txt`
    2. Set up .env file with GROQ_API_KEY
    3. Run: `streamlit run app.py`
    4. Upload medical documents
    5. Start asking healthcare questions!

    ### ⚠️ Disclaimer

    This application is for informational purposes only and should not be used as a substitute
    for professional medical advice, diagnosis, or treatment. Always consult with a qualified
    healthcare professional for medical concerns.

    ### 📞 Emergency

    **For emergencies, always call 911 or your local emergency number immediately.**

    ### 👨‍💻 Developer

    Built with ❤️ for healthcare assistance using AI technology.

    ---

    **Version:** 1.0.0
    **Last Updated:** 2024
    """)


if __name__ == "__main__":
    main()
