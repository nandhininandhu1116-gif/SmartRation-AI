
import streamlit as st

from screens.beneficiary_login import show_beneficiary_login
from screens.senior_dashboard import show_senior_dashboard


# ======================================
# PAGE CONFIGURATION
# ======================================

st.set_page_config(
    page_title="SmartRation AI - Senior Citizen",
    page_icon="👴",
    layout="wide"
)


# ======================================
# SESSION INITIALIZATION
# ======================================

st.session_state["login_type"] = "Senior Citizen"

if "beneficiary" not in st.session_state:
    st.session_state["beneficiary"] = None


# ======================================
# SENIOR CITIZEN PORTAL
# ======================================

beneficiary = st.session_state.get("beneficiary")

if isinstance(beneficiary, dict):

    category = str(
        beneficiary.get("category", "")
    ).strip().casefold()

    if category in [
        "senior citizen",
        "senior",
        "senior_citizen",
        "elderly"
    ]:

        show_senior_dashboard(beneficiary)

    else:

        st.session_state["beneficiary"] = None

        st.error(
            "This account is not registered as a Senior Citizen."
        )

        st.rerun()

else:

    show_beneficiary_login("Senior Citizen")
