
from pathlib import Path
import sys

# ======================================
# PROJECT ROOT PATH
# ======================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


import streamlit as st

from screens.owner_login import show_owner_login
from screens.owner_dashboard import show_owner_dashboard


# ======================================
# ADMIN WEBSITE CONFIGURATION
# ======================================

st.set_page_config(
    page_title="Smart Ration-BPL - Admin",
    page_icon="🏪",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ======================================
# OWNER SESSION
# ======================================

if "owner_logged_in" not in st.session_state:
    st.session_state["owner_logged_in"] = False


# ======================================
# ADMIN WEBSITE ROUTING
# ======================================

if st.session_state["owner_logged_in"]:

    show_owner_dashboard()

else:

    show_owner_login()
