"""
Appointment Agent - Handles appointment booking and scheduling
"""

from langchain_groq import ChatGroq
from typing import Dict, List
from datetime import datetime, timedelta


class AppointmentAgent:
    """Agent for managing medical appointments"""

    SPECIALTIES = [
        "General Practice",
        "Cardiology",
        "Neurology",
        "Orthopedics",
        "Pediatrics",
        "Dermatology",
        "Psychiatry",
        "Gastroenterology",
        "Ophthalmology",
        "ENT"
    ]

    AVAILABLE_SLOTS = [
        "09:00 AM", "10:00 AM", "11:00 AM",
        "02:00 PM", "03:00 PM", "04:00 PM"
    ]

    def __init__(self, groq_api_key: str, model: str = "llama-3.1-8b-instant"):
        """Initialize appointment agent"""
        self.llm = ChatGroq(
            api_key=groq_api_key,
            model=model,
            temperature=0.5,
            max_tokens=512
        )

    def suggest_specialist(self, symptoms: str) -> List[str]:
        """Suggest appropriate specialists based on symptoms"""
        try:
            prompt = f"""Symptoms: {symptoms}

From this list, which specialists would be appropriate?
{', '.join(self.SPECIALTIES)}

Return as comma-separated list."""

            response = self.llm.invoke(prompt)
            specialists = [s.strip() for s in response.content.strip().split(",")]

            return specialists[:3]
        except Exception as e:
            print(f"Error suggesting specialist: {str(e)}")
            return ["General Practice"]

    def get_available_slots(self, specialty: str, date: str = None) -> List[str]:
        """Get available appointment slots"""
        try:
            if date is None:
                date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

            return self.AVAILABLE_SLOTS
        except Exception as e:
            print(f"Error getting slots: {str(e)}")
            return self.AVAILABLE_SLOTS

    def validate_appointment_details(self, details: Dict) -> Dict:
        """Validate appointment booking details"""
        try:
            required_fields = ["patient_name", "date", "time", "specialty", "reason"]
            missing_fields = [f for f in required_fields if not details.get(f)]

            if missing_fields:
                return {
                    'valid': False,
                    'missing_fields': missing_fields,
                    'message': f"Missing: {', '.join(missing_fields)}"
                }

            # Validate date format
            try:
                appointment_date = datetime.strptime(details['date'], "%Y-%m-%d")
                if appointment_date < datetime.now():
                    return {
                        'valid': False,
                        'message': 'Cannot book appointments in the past'
                    }
            except ValueError:
                return {
                    'valid': False,
                    'message': 'Invalid date format. Use YYYY-MM-DD'
                }

            return {
                'valid': True,
                'message': 'All appointment details are valid'
            }
        except Exception as e:
            return {
                'valid': False,
                'error': str(e)
            }

    def book_appointment(
        self,
        patient_name: str,
        appointment_date: str,
        appointment_time: str,
        specialty: str,
        reason: str
    ) -> Dict:
        """Book an appointment"""
        try:
            details = {
                'patient_name': patient_name,
                'date': appointment_date,
                'time': appointment_time,
                'specialty': specialty,
                'reason': reason
            }

            # Validate details
            validation = self.validate_appointment_details(details)
            if not validation['valid']:
                return validation

            # Generate confirmation
            confirmation = {
                'status': 'confirmed',
                'appointment_id': f"APT-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                'patient_name': patient_name,
                'date': appointment_date,
                'time': appointment_time,
                'specialty': specialty,
                'reason': reason,
                'confirmation_message': f"Appointment confirmed with {specialty} on {appointment_date} at {appointment_time}"
            }

            return confirmation
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }

    def generate_appointment_reminder(self, appointment: Dict) -> str:
        """Generate appointment reminder message"""
        try:
            reminder = f"""APPOINTMENT REMINDER
---
Patient: {appointment.get('patient_name', 'N/A')}
Specialty: {appointment.get('specialty', 'N/A')}
Date: {appointment.get('date', 'N/A')}
Time: {appointment.get('time', 'N/A')}
Reason: {appointment.get('reason', 'N/A')}
---
Please arrive 10 minutes early.
Bring any relevant medical documents.
"""
            return reminder
        except Exception as e:
            return f"Error generating reminder: {str(e)}"

    def reschedule_appointment(
        self,
        appointment_id: str,
        new_date: str,
        new_time: str
    ) -> Dict:
        """Reschedule an existing appointment"""
        try:
            return {
                'status': 'rescheduled',
                'appointment_id': appointment_id,
                'new_date': new_date,
                'new_time': new_time,
                'message': f'Appointment rescheduled to {new_date} at {new_time}'
            }
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }

    def cancel_appointment(self, appointment_id: str) -> Dict:
        """Cancel an appointment"""
        try:
            return {
                'status': 'cancelled',
                'appointment_id': appointment_id,
                'message': 'Appointment has been cancelled'
            }
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }

    def get_appointment_cost_estimate(self, specialty: str) -> Dict:
        """Get estimated cost for appointment"""
        cost_estimates = {
            "General Practice": "$50-100",
            "Cardiology": "$150-300",
            "Neurology": "$200-400",
            "Orthopedics": "$150-300",
            "Pediatrics": "$75-150",
            "Dermatology": "$100-200",
            "Psychiatry": "$120-250",
            "Gastroenterology": "$200-350",
            "Ophthalmology": "$100-200",
            "ENT": "$100-200"
        }

        return {
            'specialty': specialty,
            'estimated_cost': cost_estimates.get(specialty, "Contact clinic for pricing")
        }

    def generate_next_available_date(self, days_ahead: int = 7) -> List[str]:
        """Generate next available dates for booking"""
        available_dates = []
        current_date = datetime.now()

        for i in range(1, days_ahead + 1):
            next_date = current_date + timedelta(days=i)
            # Skip weekends
            if next_date.weekday() < 5:
                available_dates.append(next_date.strftime("%Y-%m-%d"))

        return available_dates[:7]
