
import streamlit as st

from screens.beneficiary_login import show_beneficiary_login
from screens.beneficiary_dashboard import show_beneficiary_dashboard


# ======================================
# PAGE CONFIGURATION
# ======================================

st.set_page_config(
    page_title="SmartRation AI - Beneficiary",
    page_icon="🌾",
    layout="wide"
)


# ======================================
# SESSION INITIALIZATION
# ======================================

if "beneficiary" not in st.session_state:
    st.session_state["beneficiary"] = None


# ======================================
# BENEFICIARY WEBSITE
# ======================================

beneficiary = st.session_state.get("beneficiary")

if isinstance(beneficiary, dict):

    show_beneficiary_dashboard(beneficiary)

else:

    show_beneficiary_login()
