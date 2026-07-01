"""
Emergency Detection Agent - Identifies emergency symptoms and alerts
"""

from langchain_groq import ChatGroq
from typing import Dict, List


class EmergencyAgent:
    """Agent for detecting emergency symptoms"""

    # Emergency keywords for quick detection
    EMERGENCY_KEYWORDS = [
        "chest pain", "severe headache", "difficulty breathing", "unconscious",
        "severe bleeding", "choking", "severe burn", "poison", "overdose",
        "allergic reaction", "severe allergic", "anaphylaxis", "seizure",
        "stroke symptoms", "slurred speech", "sudden vision loss", "paralysis",
        "severe abdominal pain", "severe trauma", "critical", "emergency"
    ]

    def __init__(self, groq_api_key: str, model: str = "llama-3.1-8b-instant"):
        """Initialize emergency agent"""
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model=model,
            temperature=0.3,
            max_tokens=512
        )

    def detect_emergency(self, symptoms: str) -> Dict:
        """Detect if symptoms indicate emergency"""
        try:
            # Quick keyword detection
            symptoms_lower = symptoms.lower()
            keyword_detected = any(keyword in symptoms_lower for keyword in self.EMERGENCY_KEYWORDS)

            # LLM-based analysis
            prompt = f"""Symptoms: {symptoms}

CRITICAL: Determine if these symptoms require IMMEDIATE emergency medical attention (911/ambulance).
Answer: EMERGENCY: YES/NO
REASONING: [brief reasoning]
IMMEDIATE_ACTIONS: [specific immediate steps]"""

            response = self.llm.invoke(prompt)
            response_text = response.content.strip()

            is_emergency = keyword_detected or "EMERGENCY: YES" in response_text

            return {
                'is_emergency': is_emergency,
                'symptoms': symptoms,
                'analysis': response_text,
                'keyword_detected': keyword_detected
            }
        except Exception as e:
            return {
                'is_emergency': False,
                'error': str(e)
            }

    def get_emergency_actions(self, symptoms: str) -> List[str]:
        """Get immediate emergency actions"""
        try:
            prompt = f"""Symptoms: {symptoms}

List IMMEDIATE actions to take RIGHT NOW:
1. First priority
2. Second priority
3. Third priority

Be very specific and actionable."""

            response = self.llm.invoke(prompt)
            actions = [a.strip() for a in response.content.strip().split("\n") if a.strip()]

            return actions
        except Exception as e:
            return ["Call emergency services (911) immediately", "Do not wait for symptoms to worsen"]

    def emergency_alert_level(self, symptoms: str) -> Dict:
        """Determine emergency alert level"""
        try:
            prompt = f"""Symptoms: {symptoms}

Rate emergency urgency:
LEVEL: [CRITICAL/HIGH/MODERATE/LOW]
TIME_TO_SEEK_CARE: [Immediate/Within 1 hour/Within 24 hours/Non-urgent]
REASONING: [brief explanation]"""

            response = self.llm.invoke(prompt)
            response_text = response.content.strip()

            level = "LOW"
            if "CRITICAL" in response_text:
                level = "CRITICAL"
            elif "HIGH" in response_text:
                level = "HIGH"
            elif "MODERATE" in response_text:
                level = "MODERATE"

            return {
                'alert_level': level,
                'details': response_text
            }
        except Exception as e:
            return {'error': str(e), 'alert_level': 'UNKNOWN'}

    def emergency_first_aid(self, symptom_type: str) -> str:
        """Get emergency first aid instructions"""
        try:
            prompt = f"""Emergency: {symptom_type}

Provide step-by-step FIRST AID instructions for this emergency.
Keep it clear, concise, and actionable.
Include when to call emergency services."""

            response = self.llm.invoke(prompt)

            return response.content.strip()
        except Exception as e:
            return "Call emergency services (911) immediately. Wait for professional medical help."

    def contact_emergency_services(self) -> Dict:
        """Get emergency contact information"""
        return {
            'emergency_number': '911',
            'alternative_numbers': ['911', 'Emergency'],
            'instructions': 'Call 911 immediately for life-threatening emergencies',
            'poison_control': '1-800-222-1222',
            'crisis_line': '988'
        }

    def is_life_threatening(self, symptoms: str) -> bool:
        """Quick check if symptoms are life-threatening"""
        life_threatening_keywords = [
            "unconscious", "not breathing", "no pulse", "severe bleeding",
            "choking", "severe chest pain", "difficulty breathing",
            "severe allergic reaction", "poisoning", "overdose"
        ]

        symptoms_lower = symptoms.lower()
        return any(keyword in symptoms_lower for keyword in life_threatening_keywords)

    def get_recovery_monitoring(self, emergency_type: str) -> List[str]:
        """Get monitoring tips during emergency recovery"""
        try:
            prompt = f"""Emergency type: {emergency_type}

What should be monitored during recovery from this emergency?
List 5 important monitoring points."""

            response = self.llm.invoke(prompt)
            monitoring_points = [p.strip() for p in response.content.strip().split("\n") if p.strip()]

            return monitoring_points
        except Exception as e:
            return ["Follow doctor's instructions", "Take all prescribed medications", "Attend follow-up appointments"]
