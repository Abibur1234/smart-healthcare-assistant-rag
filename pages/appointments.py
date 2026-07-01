"""
Appointments Page - Appointment Booking Interface
"""

import streamlit as st
import os
from datetime import datetime, timedelta
from agents.appointment_agent import AppointmentAgent
from database.database import HealthcareDatabase


def appointments_page():
    """Appointment Booking Page"""
    st.set_page_config(
        page_title="Appointment Booking",
        page_icon="📅",
        layout="wide"
    )

    st.title("📅 Appointment Booking")
    st.markdown("Schedule medical appointments with doctors")
    st.markdown("---")

    # Initialize session state
    if 'session_id' not in st.session_state:
        st.session_state.session_id = datetime.now().strftime("%Y%m%d%H%M%S")

    # Initialize agents
    @st.cache_resource
    def init_systems():
        try:
            groq_api_key = os.getenv("GROQ_API_KEY")
            appointment_agent = AppointmentAgent(groq_api_key)
            database = HealthcareDatabase()
            return appointment_agent, database
        except Exception as e:
            st.error(f"Error initializing: {str(e)}")
            return None, None

    appointment_agent, database = init_systems()

    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("📋 Book an Appointment")

        # Patient name
        patient_name = st.text_input(
            "Patient Name:",
            placeholder="Enter your full name"
        )

        # Reason for visit
        visit_reason = st.text_area(
            "Reason for Visit:",
            placeholder="Describe why you need to see a doctor...",
            height=100
        )

        # Get specialty suggestions
        suggested_specialists = []
        if visit_reason.strip():
            suggested_specialists = appointment_agent.suggest_specialist(visit_reason)

        # Specialty selection
        specialty = st.selectbox(
            "Medical Specialty:",
            appointment_agent.SPECIALTIES,
            index=0
        )

        col1a, col1b = st.columns(2)

        with col1a:
            # Date selection
            today = datetime.now()
            available_dates = appointment_agent.generate_next_available_date(7)

            appointment_date = st.selectbox(
                "Appointment Date:",
                available_dates,
                format_func=lambda x: f"{x} ({datetime.strptime(x, '%Y-%m-%d').strftime('%A')})"
            )

        with col1b:
            # Time selection
            appointment_time = st.selectbox(
                "Appointment Time:",
                appointment_agent.AVAILABLE_SLOTS
            )

        # Book button
        if st.button("✅ Book Appointment", use_container_width=True):
            if patient_name and visit_reason and appointment_date and appointment_time:
                try:
                    # Book appointment
                    appointment = appointment_agent.book_appointment(
                        patient_name=patient_name,
                        appointment_date=appointment_date,
                        appointment_time=appointment_time,
                        specialty=specialty,
                        reason=visit_reason
                    )

                    if appointment.get('status') == 'confirmed':
                        st.success("✅ Appointment Booked Successfully!")

                        # Display confirmation
                        col1a, col1b, col1c = st.columns(3)
                        with col1a:
                            st.metric("Appointment ID", appointment['appointment_id'])
                        with col1b:
                            st.metric("Specialty", specialty)
                        with col1c:
                            st.metric("Status", "Confirmed")

                        # Display appointment details
                        st.markdown("---")
                        st.markdown("### 📝 Appointment Details")
                        st.markdown(appointment_agent.generate_appointment_reminder(appointment))

                        # Save to database
                        if database:
                            database.add_appointment(
                                session_id=st.session_state.session_id,
                                patient_name=patient_name,
                                appointment_date=appointment_date,
                                appointment_time=appointment_time,
                                doctor_specialty=specialty,
                                reason=visit_reason
                            )

                        st.balloons()
                    else:
                        st.error(f"Error: {appointment.get('message', 'Unknown error')}")

                except Exception as e:
                    st.error(f"Error booking appointment: {str(e)}")
            else:
                st.warning("Please fill in all fields!")

    with col2:
        st.subheader("💰 Cost Estimate")

        if specialty:
            cost_info = appointment_agent.get_appointment_cost_estimate(specialty)
            st.info(f"""
            **Specialty:** {specialty}
            
            **Estimated Cost:** {cost_info['estimated_cost']}
            
            *Actual cost may vary depending on location and insurance*
            """)

        st.markdown("---")
        st.subheader("⏰ Available Times")

        for time_slot in appointment_agent.AVAILABLE_SLOTS:
            st.caption(f"• {time_slot}")

    st.markdown("---")
    st.subheader("📅 My Appointments")

    if database:
        appointments = database.get_appointments(st.session_state.session_id)

        if appointments:
            for apt in appointments:
                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    st.markdown(f"**Patient:** {apt['patient_name']}")
                with col2:
                    st.markdown(f"**Specialty:** {apt['doctor_specialty']}")
                with col3:
                    st.markdown(f"**Date:** {apt['appointment_date']}")
                with col4:
                    st.markdown(f"**Time:** {apt['appointment_time']}")

                with st.expander("View Details"):
                    st.markdown(f"**Reason:** {apt['reason']}")
                    st.markdown(f"**Status:** {apt['status']}")
                    st.markdown(f"**Booked:** {apt['created_at'][:10]}")

                    col1a, col2a = st.columns(2)
                    with col1a:
                        if st.button(f"📝 Reschedule {apt['id']}", key=f"reschedule_{apt['id']}", use_container_width=True):
                            st.info("Reschedule feature coming soon!")

                    with col2a:
                        if st.button(f"❌ Cancel {apt['id']}", key=f"cancel_{apt['id']}", use_container_width=True):
                            if database.cancel_appointment(apt['id']):
                                st.success("Appointment cancelled!")
                                st.rerun()

                st.divider()
        else:
            st.info("No appointments booked yet. Book one above!")

    st.markdown("---")
    st.subheader("ℹ️ Appointment Guidelines")

    st.info("""
    ✅ **Before Your Appointment:**
    - Arrive 10 minutes early
    - Bring insurance card
    - Bring medical records
    - Make a list of symptoms/questions
    
    ✅ **During Appointment:**
    - Describe symptoms clearly
    - Mention medications
    - Ask questions
    
    ✅ **Cancellation Policy:**
    - Cancel 24 hours in advance
    - Late cancellations may incur fees
    """)


if __name__ == "__main__":
    appointments_page()
