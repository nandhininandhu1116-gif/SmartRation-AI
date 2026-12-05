
# ==========================================
# PROJECT ROOT PATH
# ==========================================

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ==========================================
# IMPORTS
# ==========================================

import streamlit as st

from screens.beneficiary_login import show_beneficiary_login
from screens.beneficiary_dashboard import show_beneficiary_dashboard


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart Ration-BPL - Beneficiary",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# SESSION INITIALIZATION
# ==========================================

if "beneficiary" not in st.session_state:
    st.session_state["beneficiary"] = None

if "beneficiary_category" not in st.session_state:
    st.session_state["beneficiary_category"] = "General"

if "page" not in st.session_state:
    st.session_state["page"] = "login"

if "portal" not in st.session_state:
    st.session_state["portal"] = None


# ==========================================
# BENEFICIARY WEBSITE ROUTING
# ==========================================

beneficiary = st.session_state.get("beneficiary")

if isinstance(beneficiary, dict) and beneficiary:

    show_beneficiary_dashboard()

else:

    show_beneficiary_login(
        expected_category="General"
    )
