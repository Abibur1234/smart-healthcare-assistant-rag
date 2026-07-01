"""
Retrieval Agent - Retrieves relevant medical information from knowledge base
"""

from langchain_groq import ChatGroq
from typing import List, Dict, Optional


class RetrievalAgent:
    """Agent for retrieving relevant medical information"""

    def __init__(self, groq_api_key: str, model: str = "llama-3.1-8b-instant"):
        """Initialize retrieval agent"""
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model=model,
            temperature=0.3,
            max_tokens=512
        )

    def evaluate_relevance(
        self,
        query: str,
        documents: List[str]
    ) -> Dict:
        """Evaluate relevance of retrieved documents"""
        try:
            doc_text = "\n---\n".join(documents[:3])  # Use top 3 docs

            prompt = f"""Query: {query}

Retrieved documents:
{doc_text}

Are these documents relevant to answer the query?
Score relevance from 0.0-1.0 and explain.
Format: RELEVANCE_SCORE: [score]
EXPLANATION: [brief explanation]"""

            response = self.llm.invoke(prompt)
            response_text = response.content.strip()

            relevance_score = 0.5
            if "RELEVANCE_SCORE:" in response_text:
                try:
                    score_part = response_text.split("RELEVANCE_SCORE:")[1].split("\n")[0].strip()
                    relevance_score = float(score_part)
                except:
                    pass

            return {
                'query': query,
                'relevance_score': relevance_score,
                'evaluation': response_text
            }
        except Exception as e:
            return {
                'error': str(e),
                'relevance_score': 0.0
            }

    def rank_documents(
        self,
        query: str,
        documents: List[Dict]
    ) -> List[Dict]:
        """Rank documents by relevance"""
        try:
            if not documents:
                return []

            ranked = sorted(
                documents,
                key=lambda x: x.get('similarity_score', 0),
                reverse=True
            )

            return ranked[:5]  # Return top 5
        except Exception as e:
            print(f"Error ranking documents: {str(e)}")
            return documents

    def generate_query_expansion(self, query: str) -> List[str]:
        """Generate expanded queries for better retrieval"""
        try:
            prompt = f"""Original query: {query}

Generate 2-3 alternative queries or related search terms to find relevant medical information.
Format as a comma-separated list."""

            response = self.llm.invoke(prompt)
            alternatives = [q.strip() for q in response.content.strip().split(",")]

            return alternatives
        except Exception as e:
            print(f"Error generating query expansion: {str(e)}")
            return [query]

    def extract_context_chunks(
        self,
        documents: List[str],
        max_length: int = 2000
    ) -> str:
        """Extract and format most relevant context chunks"""
        try:
            combined_text = ""
            for doc in documents:
                if len(combined_text) < max_length:
                    combined_text += doc + "\n---\n"
                else:
                    break

            return combined_text[:max_length]
        except Exception as e:
            print(f"Error extracting context: {str(e)}")
            return ""

    def validate_medical_context(self, context: str, query: str) -> Dict:
        """Validate that context is appropriate for medical query"""
        try:
            prompt = f"""Context: {context[:500]}...

Query: {query}

Is this medical context appropriate and helpful for this query?
Respond: VALID: [yes/no], REASON: [brief reason]"""

            response = self.llm.invoke(prompt)
            response_text = response.content.strip()

            is_valid = "yes" in response_text.lower()

            return {
                'is_valid': is_valid,
                'validation_details': response_text
            }
        except Exception as e:
            return {
                'is_valid': False,
                'error': str(e)
            }
