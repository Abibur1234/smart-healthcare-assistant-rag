"""
Symptom Analysis Agent - Analyzes patient symptoms and provides guidance
"""

from langchain_groq import ChatGroq
from typing import Dict, List
import json


class SymptomAgent:
    """Agent for symptom analysis and medical guidance"""

    def __init__(self, groq_api_key: str, model: str = "llama-3.1-8b-instant"):
        """Initialize symptom agent"""
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model=model,
            temperature=0.4,
            max_tokens=1024
        )

    def analyze_symptoms(self, symptoms: str) -> Dict:
        """Analyze symptoms and provide guidance"""
        try:
            prompt = f"""Patient symptoms: {symptoms}

Analyze these symptoms and provide:
1. Possible conditions (up to 3)
2. Severity level (low/medium/high)
3. Recommended actions (consult doctor, monitor, etc.)
4. Relevant specialists to consult

Format clearly with labels for each section."""

            response = self.llm.invoke(prompt)

            return {
                'symptoms': symptoms,
                'analysis': response.content.strip(),
                'status': 'success'
            }
        except Exception as e:
            return {
                'symptoms': symptoms,
                'error': str(e),
                'status': 'error'
            }

    def categorize_symptoms(self, symptoms: str) -> Dict:
        """Categorize symptoms into medical categories"""
        try:
            prompt = f"""Symptoms: {symptoms}

Categorize these symptoms into:
- Cardiovascular symptoms
- Respiratory symptoms
- Digestive symptoms
- Neurological symptoms
- Musculoskeletal symptoms
- Other symptoms

List which category each symptom falls into."""

            response = self.llm.invoke(prompt)

            return {
                'categorization': response.content.strip()
            }
        except Exception as e:
            return {'error': str(e)}

    def assess_severity(self, symptoms: str) -> Dict:
        """Assess severity of symptoms"""
        try:
            prompt = f"""Symptoms: {symptoms}

Assess the severity of these symptoms:
- Emergency level: Requires immediate medical attention
- Urgent level: Should be evaluated by doctor soon
- Standard level: Can be addressed in routine visit
- Mild level: Self-care may be sufficient

Provide severity assessment and brief reasoning."""

            response = self.llm.invoke(prompt)
            response_text = response.content.strip()

            severity = "standard"
            if "emergency" in response_text.lower():
                severity = "emergency"
            elif "urgent" in response_text.lower():
                severity = "urgent"
            elif "mild" in response_text.lower():
                severity = "mild"

            return {
                'severity_level': severity,
                'assessment': response_text
            }
        except Exception as e:
            return {
                'error': str(e),
                'severity_level': 'unknown'
            }

    def suggest_diagnostics(self, symptoms: str) -> List[str]:
        """Suggest diagnostic tests"""
        try:
            prompt = f"""Symptoms: {symptoms}

Suggest appropriate diagnostic tests that a doctor might order.
List 3-5 relevant tests."""

            response = self.llm.invoke(prompt)
            tests = [t.strip() for t in response.content.strip().split("\n") if t.strip()]

            return tests
        except Exception as e:
            print(f"Error suggesting diagnostics: {str(e)}")
            return []

    def recommend_preventive_measures(self, symptoms: str) -> List[str]:
        """Recommend preventive measures"""
        try:
            prompt = f"""Symptoms: {symptoms}

Based on these symptoms, recommend preventive measures and lifestyle changes.
List 3-5 practical suggestions."""

            response = self.llm.invoke(prompt)
            measures = [m.strip() for m in response.content.strip().split("\n") if m.strip()]

            return measures
        except Exception as e:
            print(f"Error recommending preventive measures: {str(e)}")
            return []

    def get_first_aid_advice(self, symptoms: str) -> str:
        """Get immediate first aid advice for symptoms"""
        try:
            prompt = f"""Symptoms: {symptoms}

Provide brief first aid or immediate care advice for these symptoms.
Keep it concise and practical."""

            response = self.llm.invoke(prompt)

            return response.content.strip()
        except Exception as e:
            return f"Please consult a healthcare professional for: {symptoms}"
