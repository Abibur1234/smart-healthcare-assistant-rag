"""
Symptom Checker Page - Symptom Analysis Interface
"""

import streamlit as st
import os
from datetime import datetime
from agents.symptom_agent import SymptomAgent
from agents.emergency_agent import EmergencyAgent
from agents.recommendation_agent import RecommendationAgent
from database.database import HealthcareDatabase


def symptom_checker_page():
    """Symptom Checker Page"""
    st.set_page_config(
        page_title="Symptom Checker",
        page_icon="🩺",
        layout="wide"
    )

    st.title("🩺 Symptom Checker")
    st.markdown("Analyze your symptoms and get healthcare guidance")
    st.markdown("---")

    # Initialize session state
    if 'session_id' not in st.session_state:
        st.session_state.session_id = datetime.now().strftime("%Y%m%d%H%M%S")

    # Initialize agents
    @st.cache_resource
    def init_agents():
        try:
            groq_api_key = os.getenv("GROQ_API_KEY")
            symptom_agent = SymptomAgent(groq_api_key)
            emergency_agent = EmergencyAgent(groq_api_key)
            recommendation_agent = RecommendationAgent(groq_api_key)
            database = HealthcareDatabase()
            return symptom_agent, emergency_agent, recommendation_agent, database
        except Exception as e:
            st.error(f"Error initializing: {str(e)}")
            return None, None, None, None

    symptom_agent, emergency_agent, recommendation_agent, database = init_agents()

    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("📝 Describe Your Symptoms")

        # Symptom input
        symptoms = st.text_area(
            "Describe your symptoms in detail:",
            placeholder="Example: I have a headache and fever for 2 days...",
            height=150
        )

        # Additional info
        col1a, col1b = st.columns(2)
        with col1a:
            symptom_duration = st.selectbox(
                "Duration of symptoms:",
                ["Less than 1 hour", "1-12 hours", "12-24 hours", "1-7 days", "More than 7 days"]
            )

        with col1b:
            pain_level = st.slider("Pain level (if applicable):", 0, 10, 5)

        if st.button("🔍 Analyze Symptoms", use_container_width=True):
            if symptoms.strip():
                with st.spinner("Analyzing symptoms..."):
                    try:
                        # Check for emergency
                        emergency_result = emergency_agent.detect_emergency(symptoms)

                        if emergency_result['is_emergency']:
                            st.error("⚠️ EMERGENCY DETECTED!")
                            st.markdown("### 🚨 IMMEDIATE ACTION REQUIRED")

                            emergency_actions = emergency_agent.get_emergency_actions(symptoms)
                            for i, action in enumerate(emergency_actions, 1):
                                st.markdown(f"**{i}. {action}**")

                            st.markdown("---")
                            st.markdown("""
                            **Emergency Contacts:**
                            - Emergency: **911**
                            - Poison Control: **1-800-222-1222**
                            - Crisis Line: **988**
                            """)
                        else:
                            # Analyze symptoms
                            analysis = symptom_agent.analyze_symptoms(symptoms)

                            if analysis['status'] == 'success':
                                st.success("Symptom analysis completed")

                                # Display analysis
                                st.markdown("### 📋 Analysis")
                                st.markdown(analysis['analysis'])

                                # Get severity
                                severity = symptom_agent.assess_severity(symptoms)
                                st.markdown("---")
                                st.markdown(f"### ⚠️ Severity: **{severity['severity_level'].upper()}**")
                                st.info(severity['assessment'])

                                # Get recommendations
                                recommendations = recommendation_agent.generate_medical_recommendations(symptoms)
                                if recommendations['status'] == 'success':
                                    st.markdown("---")
                                    st.markdown("### 💊 Recommendations")
                                    st.markdown(recommendations['recommendations'])

                                # Suggest specialists
                                specialists = recommendation_agent.suggest_specialists(symptoms)
                                if specialists:
                                    st.markdown("---")
                                    st.markdown("### 🏥 Recommended Specialists")
                                    for spec in specialists:
                                        st.markdown(f"• {spec['suggestion']}")

                                # Save to database
                                if database:
                                    database.add_symptom_analysis(
                                        session_id=st.session_state.session_id,
                                        symptoms=symptoms,
                                        analysis=analysis['analysis'],
                                        recommendations=recommendations.get('recommendations', ''),
                                        emergency_detected=1 if emergency_result['is_emergency'] else 0
                                    )
                            else:
                                st.error(f"Error: {analysis.get('error', 'Unknown error')}")

                    except Exception as e:
                        st.error(f"Error analyzing symptoms: {str(e)}")
            else:
                st.warning("Please describe your symptoms first!")

    with col2:
        st.subheader("📊 Information")

        st.info("""
        **This tool provides:**
        - Symptom analysis
        - Severity assessment
        - Specialist recommendations
        - First aid advice
        
        **⚠️ IMPORTANT:**
        This is NOT a medical diagnosis.
        Always consult a healthcare professional.
        
        **🚨 Emergency?**
        Call 911 immediately!
        """)

        st.markdown("---")
        st.subheader("📚 Common Symptoms")

        common_symptoms = {
            "Fever": "High body temperature",
            "Headache": "Head pain",
            "Cough": "Persistent cough",
            "Fatigue": "Extreme tiredness",
            "Nausea": "Stomach discomfort"
        }

        for symptom, description in common_symptoms.items():
            st.caption(f"• {symptom}: {description}")

    st.markdown("---")
    st.subheader("📜 Symptom History")

    if database:
        history = database.get_symptom_history(st.session_state.session_id)

        if history:
            for item in history:
                with st.expander(f"📋 {item['created_at'][:10]} - {item['symptoms'][:50]}..."):
                    st.markdown("**Symptoms:**")
                    st.write(item['symptoms'])

                    st.markdown("**Analysis:**")
                    st.write(item['analysis'])

                    if item['emergency_detected']:
                        st.error("⚠️ Emergency symptoms detected")
        else:
            st.info("No symptom analysis history yet")


if __name__ == "__main__":
    symptom_checker_page()
