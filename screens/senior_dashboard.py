
import streamlit as st

from screens.beneficiary_dashboard import show_beneficiary_dashboard


# =====================================================
# SENIOR CITIZEN DASHBOARD
# =====================================================

SENIOR_CATEGORY = "Senior Citizen"


def normalize_category(category):

    category = str(category or "").strip().lower()

    category_mapping = {
        "senior": "senior citizen",
        "senior citizen": "senior citizen",
        "senior citizens": "senior citizen",
        "senior_citizen": "senior citizen",
        "elderly": "senior citizen",
        "general": "general",
        "disability": "disability",
        "disabled": "disability",
        "handicapped": "disability"
    }

    return category_mapping.get(category, category)


def show_senior_dashboard(beneficiary=None):

    # -------------------------------------------------
    # GET LOGGED-IN BENEFICIARY
    # -------------------------------------------------

    if beneficiary is None:

        beneficiary = (
            st.session_state.get("beneficiary")
            or st.session_state.get("logged_in_beneficiary")
            or st.session_state.get("current_beneficiary")
        )

    # -------------------------------------------------
    # VALIDATE BENEFICIARY
    # -------------------------------------------------

    if not isinstance(beneficiary, dict):

        st.error(
            "Senior Citizen information not found. Please login again."
        )

        return

    # -------------------------------------------------
    # CHECK CATEGORY
    # -------------------------------------------------

    actual_category = normalize_category(
        beneficiary.get("category")
        or beneficiary.get("beneficiary_category")
    )

    if actual_category != "senior citizen":

        st.error(
            "Access Denied! Only Senior Citizen beneficiaries "
            "can access this dashboard."
        )

        return

    # -------------------------------------------------
    # CREATE SENIOR BENEFICIARY DATA
    # -------------------------------------------------

    senior_beneficiary = dict(beneficiary)

    senior_beneficiary["category"] = SENIOR_CATEGORY

    # -------------------------------------------------
    # SAVE BENEFICIARY IN SESSION
    # -------------------------------------------------

    st.session_state["beneficiary"] = senior_beneficiary

    # -------------------------------------------------
    # DISPLAY SENIOR DASHBOARD
    # -------------------------------------------------

    show_beneficiary_dashboard()
