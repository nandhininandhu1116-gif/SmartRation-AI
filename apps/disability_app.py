
import streamlit as st

from screens.beneficiary_login import (
    show_beneficiary_login
)

from screens.disability_dashboard import (
    show_disability_dashboard
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartRation AI - Disability Portal",
    page_icon="🌾",
    layout="wide"
)


# ==========================================
# DISABILITY PORTAL
# ==========================================

if st.session_state.get("page") == "disability_dashboard":

    show_disability_dashboard()

else:

    # IMPORTANT:
    # Always pass Disability category.
    show_beneficiary_login(
        expected_category="Person with Disability"
    )
