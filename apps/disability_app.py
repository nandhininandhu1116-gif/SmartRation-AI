
from pathlib import Path
import sys
import streamlit as st


# ==========================================
# PROJECT ROOT PATH
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ==========================================
# IMPORT MODULES
# ==========================================

from screens.beneficiary_login import show_beneficiary_login
from screens.disability_dashboard import show_disability_dashboard


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart Ration-BPL - Disability Portal",
    page_icon="🌾",
    layout="wide"
)


# ==========================================
# SESSION INITIALIZATION
# ==========================================

st.session_state["login_type"] = "Person with Disability"

if "beneficiary" not in st.session_state:
    st.session_state["beneficiary"] = None


# ==========================================
# DISABILITY PORTAL
# ==========================================

beneficiary = st.session_state.get("beneficiary")


if isinstance(beneficiary, dict):

    category = str(
        beneficiary.get("category")
        or beneficiary.get("beneficiary_category")
        or ""
    ).strip().lower().replace("_", " ")

    allowed_categories = [
        "disability",
        "disabled",
        "handicapped",
        "handicap",
        "person with disability",
        "person with disabilities",
        "pwd"
    ]

    if category in allowed_categories:

        show_disability_dashboard(beneficiary)

    else:

        st.session_state["beneficiary"] = None

        st.error(
            "This account is not registered as a Disability beneficiary."
        )

        st.rerun()

else:

    show_beneficiary_login(
        expected_category="Person with Disability"
    )
