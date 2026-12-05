
import streamlit as st

from screens.beneficiary_dashboard import show_beneficiary_dashboard


# =====================================================
# HANDICAPPED / DISABILITY DASHBOARD
# =====================================================

DISABILITY_CATEGORY = "Person with Disability"


def normalize_category(category):

    category = str(category or "").strip().lower()

    category_mapping = {
        "disability": "person with disability",
        "disabled": "person with disability",
        "handicapped": "person with disability",
        "handicap": "person with disability",
        "person with disability": "person with disability",
        "person with disabilities": "person with disability",
        "pwd": "person with disability",
        "general": "general",
        "senior": "senior citizen",
        "senior citizen": "senior citizen",
        "senior citizens": "senior citizen",
        "senior_citizen": "senior citizen",
        "elderly": "senior citizen"
    }

    return category_mapping.get(category, category)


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
    # CHECK BENEFICIARY CATEGORY
    # -----------------------------------------------

    actual_category = normalize_category(
        beneficiary.get("category")
        or beneficiary.get("beneficiary_category")
    )

    if actual_category != "person with disability":

        st.error(
            "Access Denied! Only Disability beneficiaries "
            "can access this dashboard."
        )

        return

    # -----------------------------------------------
    # CREATE SEPARATE BENEFICIARY DATA
    # -----------------------------------------------

    disability_beneficiary = dict(beneficiary)

    disability_beneficiary["category"] = DISABILITY_CATEGORY

    # -----------------------------------------------
    # UPDATE SESSION DETAILS
    # -----------------------------------------------

    st.session_state["beneficiary"] = disability_beneficiary

    st.session_state["beneficiary_category"] = DISABILITY_CATEGORY

    st.session_state["portal"] = "disability"

    # -----------------------------------------------
    # DISPLAY DISABILITY DASHBOARD
    # -----------------------------------------------

    show_beneficiary_dashboard()
