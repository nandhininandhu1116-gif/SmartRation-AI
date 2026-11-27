
import streamlit as st

from screens.beneficiary_dashboard import (
    show_beneficiary_dashboard
)


# =====================================================
# HANDICAPPED / DISABILITY DASHBOARD
# =====================================================

def show_disability_dashboard(beneficiary=None):

    # -----------------------------------------------
    # GET LOGGED-IN BENEFICIARY
    # -----------------------------------------------

    if beneficiary is None:

        beneficiary = (
            st.session_state.get("beneficiary")
            or st.session_state.get("logged_in_beneficiary")
            or st.session_state.get("current_beneficiary")
        )

    # -----------------------------------------------
    # VALIDATE BENEFICIARY
    # -----------------------------------------------

    if not isinstance(beneficiary, dict):

        st.error(
            "Disability beneficiary information not found. "
            "Please login again."
        )

        return

    # -----------------------------------------------
    # CREATE SEPARATE BENEFICIARY DATA
    # -----------------------------------------------

    disability_beneficiary = dict(beneficiary)

    # Standard category used by the dashboard
    disability_beneficiary["category"] = (
        "Person with Disability"
    )

    # -----------------------------------------------
    # UPDATE SESSION DETAILS
    # -----------------------------------------------

    st.session_state["beneficiary"] = (
        disability_beneficiary
    )

    st.session_state["beneficiary_category"] = (
        "Person with Disability"
    )

    st.session_state["portal"] = "disability"

    # -----------------------------------------------
    # DISPLAY DISABILITY DASHBOARD
    # -----------------------------------------------

    show_beneficiary_dashboard(
        disability_beneficiary
    )
