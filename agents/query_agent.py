"""
Query Agent - Understands user intent and routes queries appropriately
"""

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from typing import Dict


class QueryAgent:
    """Agent for understanding user query intent"""

    def __init__(self, groq_api_key: str, model: str = "llama-3.1-8b-instant"):
        """Initialize query agent"""
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model=model,
            temperature=0.5,
            max_tokens=512
        )

        self.intent_template = """Analyze the user query and determine its type.

Query: {query}

Determine the query type from these categories:
- symptom_analysis: User is describing symptoms
- appointment_booking: User wants to book an appointment
- general_medical_info: User asking for general medical information
- emergency_check: User mentions emergency situation
- medication_info: User asking about medications
- treatment_advice: User asking about treatment options
- other: Other healthcare related queries

Respond with ONLY the query type in format: TYPE: [type_name]
Also provide INTENT_SCORE (0.0-1.0) indicating confidence."""

    def analyze_query(self, query: str) -> Dict:
        """Analyze user query to determine intent"""
        try:
            prompt = PromptTemplate(
                template=self.intent_template,
                input_variables=["query"]
            )

            formatted_prompt = prompt.format(query=query)
            response = self.llm.invoke(formatted_prompt)
            response_text = response.content.strip()

            # Parse response
            query_type = "other"
            intent_score = 0.5

            if "TYPE:" in response_text:
                parts = response_text.split("TYPE:")
                if len(parts) > 1:
                    type_part = parts[1].split("\n")[0].strip()
                    query_type = type_part.lower()

            if "INTENT_SCORE:" in response_text:
                try:
                    score_part = response_text.split("INTENT_SCORE:")[1].split("\n")[0].strip()
                    intent_score = float(score_part)
                except:
                    pass

            return {
                'query': query,
                'query_type': query_type,
                'intent_score': intent_score,
                'raw_analysis': response_text
            }
        except Exception as e:
            return {
                'query': query,
                'query_type': 'other',
                'intent_score': 0.0,
                'error': str(e)
            }

    def extract_entities(self, query: str) -> Dict:
        """Extract key entities from query"""
        try:
            entity_template = """Extract key medical entities from the query.

Query: {query}

Extract: symptoms, conditions, medications, treatments mentioned.
Format: SYMPTOMS: [list], CONDITIONS: [list], MEDICATIONS: [list]"""

            prompt = PromptTemplate(
                template=entity_template,
                input_variables=["query"]
            )

            formatted_prompt = prompt.format(query=query)
            response = self.llm.invoke(formatted_prompt)

            return {
                'entities': response.content.strip()
            }
        except Exception as e:
            return {'error': str(e)}

    def generate_clarification(self, query: str) -> str:
        """Generate clarifying questions if query is ambiguous"""
        try:
            clarify_template = """The user asked: {query}

Generate a brief clarifying question to better understand their healthcare need.
Keep it short and specific."""

            prompt = PromptTemplate(
                template=clarify_template,
                input_variables=["query"]
            )

            formatted_prompt = prompt.format(query=query)
            response = self.llm.invoke(formatted_prompt)

            return response.content.strip()
        except Exception as e:
            return f"Could you provide more details about: {query}?"
