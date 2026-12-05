
from pathlib import Path
import sys
import streamlit as st


# ======================================
# PROJECT ROOT PATH
# ======================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ======================================
# IMPORT MODULES
# ======================================

from screens.beneficiary_login import show_beneficiary_login
from screens.senior_dashboard import show_senior_dashboard


# ======================================
# PAGE CONFIGURATION
# ======================================

st.set_page_config(
    page_title="Smart Ration-BPL - Senior Citizen",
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
    ).strip().casefold().replace("_", " ")

    if category in [
        "senior citizen",
        "senior",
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
