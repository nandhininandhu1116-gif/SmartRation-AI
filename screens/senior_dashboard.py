
import streamlit as st

from screens.beneficiary_dashboard import (
    show_beneficiary_dashboard
)


# =====================================================
# SENIOR CITIZEN DASHBOARD
# =====================================================

def show_senior_dashboard(beneficiary=None):

    # Get logged-in beneficiary
    if beneficiary is None:

        beneficiary = (
            st.session_state.get("beneficiary")
            or st.session_state.get("logged_in_beneficiary")
            or st.session_state.get("current_beneficiary")
        )

    # Validate beneficiary
    if not isinstance(beneficiary, dict):

        st.error(
            "Senior Citizen information not found. Please login again."
        )

        return

    # Create separate beneficiary data
    senior_beneficiary = dict(beneficiary)

    # Set Senior Citizen category
    senior_beneficiary["category"] = "Senior Citizen"

    # Preserve the existing Beneficiary Dashboard interface
    # Navigation, language, notifications and other features
    show_beneficiary_dashboard(senior_beneficiary)
