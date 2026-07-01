"""
Chatbot Page - Healthcare Chatbot Interface
"""

import streamlit as st
import os
from datetime import datetime
from rag.rag_pipeline import RAGPipeline
from agents.query_agent import QueryAgent
from agents.retrieval_agent import RetrievalAgent
from agents.symptom_agent import SymptomAgent
from agents.emergency_agent import EmergencyAgent
from database.database import HealthcareDatabase


def chatbot_page():
    """Healthcare Chatbot Page"""
    st.set_page_config(
        page_title="Healthcare Chatbot",
        page_icon="💬",
        layout="wide"
    )

    st.title("🏥 Healthcare Assistant Chatbot")
    st.markdown("---")

    # Initialize session state
    if 'session_id' not in st.session_state:
        st.session_state.session_id = datetime.now().strftime("%Y%m%d%H%M%S")

    if 'messages' not in st.session_state:
        st.session_state.messages = []

    if 'agents_initialized' not in st.session_state:
        st.session_state.agents_initialized = False

    # Initialize agents and RAG
    @st.cache_resource
    def init_agents():
        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            raise ValueError("GROQ_API_KEY not found in .env")

        rag_pipeline = RAGPipeline(
            groq_api_key=groq_api_key,
            vectorstore_path="./vectorstore"
        )
        query_agent = QueryAgent(groq_api_key)
        retrieval_agent = RetrievalAgent(groq_api_key)
        symptom_agent = SymptomAgent(groq_api_key)
        emergency_agent = EmergencyAgent(groq_api_key)
        database = HealthcareDatabase()

        return rag_pipeline, query_agent, retrieval_agent, symptom_agent, emergency_agent, database

    if not st.session_state.agents_initialized:
        try:
            rag, query_agent, retrieval_agent, symptom_agent, emergency_agent, database = init_agents()
            st.session_state.rag = rag
            st.session_state.query_agent = query_agent
            st.session_state.retrieval_agent = retrieval_agent
            st.session_state.symptom_agent = symptom_agent
            st.session_state.emergency_agent = emergency_agent
            st.session_state.database = database
            st.session_state.agents_initialized = True
        except Exception as e:
            st.error(f"Error initializing agents: {str(e)}")

    # Sidebar
    with st.sidebar:
        st.header("📋 Chat Options")

        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            if st.session_state.database:
                st.session_state.database.clear_chat_history(st.session_state.session_id)
            st.success("Chat history cleared!")

        st.markdown("---")
        st.subheader("📊 Statistics")

        if st.session_state.database:
            stats = st.session_state.database.get_stats(st.session_state.session_id)
            st.metric("Chat Messages", stats['chat_messages'])
            st.metric("Appointments", stats['appointments'])
            st.metric("Symptom Analyses", stats['symptom_analyses'])

    # Main chat area
    col1, col2 = st.columns([1, 4])
    with col1:
        st.markdown("""
        ### Quick Actions
        - Ask medical questions
        - Describe your symptoms
        - Get health recommendations
        - Check emergency symptoms
        """)

    with col2:
        # Display chat history
        st.subheader("💬 Conversation")

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat input
        if prompt := st.chat_input("Ask a healthcare question..."):
            # Add user message
            st.session_state.messages.append({"role": "user", "content": prompt})

            with st.chat_message("user"):
                st.markdown(prompt)

            # Process message
            with st.chat_message("assistant"):
                st.write("Analyzing your query...")

                try:
                    # Analyze query intent
                    intent_analysis = st.session_state.query_agent.analyze_query(prompt)
                    query_type = intent_analysis.get('query_type', 'other')

                    # Check for emergency
                    emergency_check = st.session_state.emergency_agent.detect_emergency(prompt)

                    if emergency_check['is_emergency']:
                        st.error("⚠️ EMERGENCY DETECTED!")
                        emergency_actions = st.session_state.emergency_agent.get_emergency_actions(prompt)
                        response = f"""
🚨 **EMERGENCY ALERT** 🚨

**Immediate Actions:**
{chr(10).join(f'• {action}' for action in emergency_actions)}

**Call 911 immediately if:**
- Not breathing
- Unconscious
- Severe bleeding
- Chest pain

Emergency Contact: **911**
Poison Control: **1-800-222-1222**
Crisis Line: **988**
"""
                    else:
                        # Search vector store
                        search_results = st.session_state.rag.search_documents(prompt, k=5)

                        if search_results and not search_results[0].get('error'):
                            # Retrieve context
                            retrieved_context = "\n---\n".join(
                                [r.get('content', '') for r in search_results if 'content' in r]
                            )

                            # Generate response
                            response = st.session_state.rag.generate_response(prompt, retrieved_context)
                        else:
                            response = st.session_state.rag.generate_response(prompt)

                    st.markdown(response)

                    # Save to database
                    if st.session_state.database:
                        st.session_state.database.add_chat_message(
                            session_id=st.session_state.session_id,
                            user_message=prompt,
                            assistant_response=response,
                            query_type=query_type
                        )

                except Exception as e:
                    st.error(f"Error processing query: {str(e)}")
                    response = f"Error: {str(e)}"

            st.session_state.messages.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    chatbot_page()
