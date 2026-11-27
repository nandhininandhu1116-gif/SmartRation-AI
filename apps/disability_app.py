
import streamlit as st

from screens.beneficiary_login import show_beneficiary_login
from screens.disability_dashboard import show_disability_dashboard


st.set_page_config(
    page_title="SmartRation AI - Disability Portal",
    page_icon="♿",
    layout="wide"
)

# Disability login category
st.session_state["login_type"] = "Person with Disability"

if "beneficiary" not in st.session_state:
    st.session_state["beneficiary"] = None

beneficiary = st.session_state.get("beneficiary")

if isinstance(beneficiary, dict):

    if beneficiary.get("category") == "Person with Disability":

        show_disability_dashboard(beneficiary)

    else:

        st.session_state["beneficiary"] = None

        st.error(
            "This account is not registered as a Person with Disability."
        )

        st.rerun()

else:

    show_beneficiary_login()
