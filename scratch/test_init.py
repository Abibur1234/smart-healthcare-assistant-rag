import os
import sys
from dotenv import load_dotenv
load_dotenv()

from rag.rag_pipeline import RAGPipeline
from agents.query_agent import QueryAgent
from agents.retrieval_agent import RetrievalAgent
from agents.symptom_agent import SymptomAgent
from agents.emergency_agent import EmergencyAgent
from database.database import HealthcareDatabase

def test_init():
    try:
        groq_api_key = os.getenv("GROQ_API_KEY")
        print(f"Using GROQ_API_KEY: {groq_api_key[:10]}... if key is valid")
        
        print("Initializing RAGPipeline...")
        rag_pipeline = RAGPipeline(
            groq_api_key=groq_api_key,
            vectorstore_path="./vectorstore"
        )
        print("RAGPipeline initialized successfully.")
        
        print("Initializing QueryAgent...")
        query_agent = QueryAgent(groq_api_key)
        print("QueryAgent initialized successfully.")
        
        print("Initializing RetrievalAgent...")
        retrieval_agent = RetrievalAgent(groq_api_key)
        print("RetrievalAgent initialized successfully.")
        
        print("Initializing SymptomAgent...")
        symptom_agent = SymptomAgent(groq_api_key)
        print("SymptomAgent initialized successfully.")
        
        print("Initializing EmergencyAgent...")
        emergency_agent = EmergencyAgent(groq_api_key)
        print("EmergencyAgent initialized successfully.")
        
        print("Initializing HealthcareDatabase...")
        database = HealthcareDatabase()
        print("HealthcareDatabase initialized successfully.")
        
        print("All agents initialized successfully!")
    except Exception as e:
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_init()
