"""
Database module for SQLite operations
Handles chat history and appointments storage
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Tuple
import json


class HealthcareDatabase:
    """SQLite database for healthcare assistant"""

    def __init__(self, db_path: str = "./database/healthcare.db"):
        """Initialize database connection"""
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_database()

    def get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Chat history table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                user_message TEXT NOT NULL,
                assistant_response TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                query_type TEXT,
                retrieved_context TEXT
            )
        """)

        # Appointments table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                patient_name TEXT NOT NULL,
                appointment_date TEXT NOT NULL,
                appointment_time TEXT NOT NULL,
                doctor_specialty TEXT NOT NULL,
                reason TEXT NOT NULL,
                status TEXT DEFAULT 'Scheduled',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Medical documents table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS medical_documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                file_path TEXT NOT NULL,
                upload_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                chunks_count INTEGER,
                embeddings_generated INTEGER DEFAULT 0
            )
        """)

        # Symptom analysis history table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS symptom_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                symptoms TEXT NOT NULL,
                analysis TEXT NOT NULL,
                recommendations TEXT NOT NULL,
                emergency_detected INTEGER DEFAULT 0,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()
        conn.close()

    def add_chat_message(
        self,
        session_id: str,
        user_message: str,
        assistant_response: str,
        query_type: str = "general",
        retrieved_context: str = ""
    ) -> int:
        """Add chat message to history"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO chat_history 
            (session_id, user_message, assistant_response, query_type, retrieved_context)
            VALUES (?, ?, ?, ?, ?)
        """, (session_id, user_message, assistant_response, query_type, retrieved_context))

        conn.commit()
        message_id = cursor.lastrowid
        conn.close()
        return message_id

    def get_chat_history(self, session_id: str, limit: int = 50) -> List[Dict]:
        """Get chat history for a session"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM chat_history 
            WHERE session_id = ? 
            ORDER BY timestamp DESC 
            LIMIT ?
        """, (session_id, limit))

        messages = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return list(reversed(messages))

    def clear_chat_history(self, session_id: str) -> int:
        """Clear chat history for a session"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM chat_history WHERE session_id = ?", (session_id,))
        conn.commit()
        rows_deleted = cursor.rowcount
        conn.close()
        return rows_deleted

    def add_appointment(
        self,
        session_id: str,
        patient_name: str,
        appointment_date: str,
        appointment_time: str,
        doctor_specialty: str,
        reason: str
    ) -> int:
        """Add appointment to database"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO appointments 
            (session_id, patient_name, appointment_date, appointment_time, 
             doctor_specialty, reason, status)
            VALUES (?, ?, ?, ?, ?, ?, 'Scheduled')
        """, (session_id, patient_name, appointment_date, appointment_time, 
              doctor_specialty, reason))

        conn.commit()
        appointment_id = cursor.lastrowid
        conn.close()
        return appointment_id

    def get_appointments(self, session_id: str) -> List[Dict]:
        """Get all appointments for a session"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM appointments 
            WHERE session_id = ? 
            ORDER BY appointment_date DESC
        """, (session_id,))

        appointments = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return appointments

    def cancel_appointment(self, appointment_id: int) -> bool:
        """Cancel an appointment"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE appointments SET status = ? WHERE id = ?",
            ('Cancelled', appointment_id)
        )

        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        return success

    def add_document(
        self,
        filename: str,
        file_path: str,
        chunks_count: int
    ) -> int:
        """Add medical document to database"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO medical_documents 
            (filename, file_path, chunks_count, embeddings_generated)
            VALUES (?, ?, ?, 1)
        """, (filename, file_path, chunks_count))

        conn.commit()
        doc_id = cursor.lastrowid
        conn.close()
        return doc_id

    def get_documents(self) -> List[Dict]:
        """Get all medical documents"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM medical_documents ORDER BY upload_date DESC")
        documents = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return documents

    def add_symptom_analysis(
        self,
        session_id: str,
        symptoms: str,
        analysis: str,
        recommendations: str,
        emergency_detected: int = 0
    ) -> int:
        """Add symptom analysis to database"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO symptom_analysis 
            (session_id, symptoms, analysis, recommendations, emergency_detected)
            VALUES (?, ?, ?, ?, ?)
        """, (session_id, symptoms, analysis, recommendations, emergency_detected))

        conn.commit()
        analysis_id = cursor.lastrowid
        conn.close()
        return analysis_id

    def get_symptom_history(self, session_id: str) -> List[Dict]:
        """Get symptom analysis history for a session"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM symptom_analysis 
            WHERE session_id = ? 
            ORDER BY created_at DESC 
            LIMIT 20
        """, (session_id,))

        history = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return history

    def get_stats(self, session_id: str) -> Dict:
        """Get database statistics for a session"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) as count FROM chat_history WHERE session_id = ?", (session_id,))
        chat_count = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) as count FROM appointments WHERE session_id = ?", (session_id,))
        appointment_count = cursor.fetchone()['count']

        cursor.execute("SELECT COUNT(*) as count FROM symptom_analysis WHERE session_id = ?", (session_id,))
        symptom_count = cursor.fetchone()['count']

        conn.close()

        return {
            'chat_messages': chat_count,
            'appointments': appointment_count,
            'symptom_analyses': symptom_count
        }
