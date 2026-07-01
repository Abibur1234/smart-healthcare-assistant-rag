"""
Recommendation Agent - Generates healthcare recommendations
"""

from langchain_groq import ChatGroq
from typing import Dict, List


class RecommendationAgent:
    """Agent for generating healthcare recommendations"""

    def __init__(self, groq_api_key: str, model: str = "llama-3.1-8b-instant"):
        """Initialize recommendation agent"""
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model=model,
            temperature=0.6,
            max_tokens=1024
        )

    def generate_medical_recommendations(
        self,
        symptoms: str,
        medical_history: str = ""
    ) -> Dict:
        """Generate medical recommendations"""
        try:
            prompt = f"""Symptoms: {symptoms}
{'Medical History: ' + medical_history if medical_history else ''}

Generate comprehensive healthcare recommendations including:
1. Immediate actions to take
2. Specialist to consult
3. Lifestyle modifications
4. When to seek emergency care

Format with clear sections."""

            response = self.llm.invoke(prompt)

            return {
                'recommendations': response.content.strip(),
                'status': 'success'
            }
        except Exception as e:
            return {
                'error': str(e),
                'status': 'error'
            }

    def suggest_specialists(self, symptoms: str) -> List[Dict]:
        """Suggest appropriate medical specialists"""
        try:
            prompt = f"""Symptoms: {symptoms}

Based on these symptoms, suggest 2-3 appropriate medical specialists with brief reasons."""

            response = self.llm.invoke(prompt)
            response_text = response.content.strip()

            specialists = []
            lines = response_text.split("\n")
            for line in lines:
                if line.strip():
                    specialists.append({'suggestion': line.strip()})

            return specialists
        except Exception as e:
            print(f"Error suggesting specialists: {str(e)}")
            return []

    def recommend_lifestyle_changes(self, condition: str) -> List[str]:
        """Recommend lifestyle changes for a condition"""
        try:
            prompt = f"""Condition: {condition}

Recommend 5 practical lifestyle changes that could help manage this condition.
Be specific and actionable."""

            response = self.llm.invoke(prompt)
            changes = [c.strip() for c in response.content.strip().split("\n") if c.strip()]

            return changes
        except Exception as e:
            print(f"Error recommending lifestyle changes: {str(e)}")
            return []

    def suggest_follow_up_care(self, initial_diagnosis: str) -> Dict:
        """Suggest follow-up care plan"""
        try:
            prompt = f"""Initial diagnosis: {initial_diagnosis}

Create a follow-up care plan including:
1. Follow-up appointment timeline
2. Tests to monitor
3. Medications/treatments to continue
4. Red flags to watch for"""

            response = self.llm.invoke(prompt)

            return {
                'follow_up_plan': response.content.strip()
            }
        except Exception as e:
            return {'error': str(e)}

    def personalized_health_tips(self, health_profile: str) -> List[str]:
        """Generate personalized health tips"""
        try:
            prompt = f"""Health profile: {health_profile}

Generate 5 personalized health tips based on this profile.
Focus on practical, actionable advice."""

            response = self.llm.invoke(prompt)
            tips = [t.strip() for t in response.content.strip().split("\n") if t.strip()]

            return tips
        except Exception as e:
            print(f"Error generating health tips: {str(e)}")
            return []

    def medication_information(self, medication_name: str) -> Dict:
        """Provide medication information"""
        try:
            prompt = f"""Medication: {medication_name}

Provide:
1. Common uses
2. Typical dosage
3. Possible side effects
4. Drug interactions to watch for
5. When to contact doctor"""

            response = self.llm.invoke(prompt)

            return {
                'medication': medication_name,
                'information': response.content.strip()
            }
        except Exception as e:
            return {
                'error': str(e),
                'medication': medication_name
            }

    def assess_risk_factors(self, patient_info: str) -> Dict:
        """Assess health risk factors"""
        try:
            prompt = f"""Patient information: {patient_info}

Assess major health risk factors and provide:
1. Identified risk factors
2. Risk level (low/medium/high)
3. Preventive measures
4. Recommended screenings"""

            response = self.llm.invoke(prompt)

            return {
                'risk_assessment': response.content.strip()
            }
        except Exception as e:
            return {'error': str(e)}
