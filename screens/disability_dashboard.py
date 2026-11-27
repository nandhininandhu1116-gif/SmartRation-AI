
import streamlit as st

from screens.beneficiary_dashboard import show_beneficiary_dashboard


def show_disability_dashboard(beneficiary=None):

    st.title("♿ Person with Disability Dashboard")

    if beneficiary is None:

        beneficiary = (
            st.session_state.get("beneficiary")
            or st.session_state.get("logged_in_beneficiary")
            or st.session_state.get("current_beneficiary")
        )

    if not isinstance(beneficiary, dict):

        st.error(
            "Disability beneficiary information not found. Please login again."
        )

        return

    if beneficiary.get("category") != "Person with Disability":

        st.error("Invalid beneficiary category.")
        return

    disability_beneficiary = dict(beneficiary)

    disability_beneficiary["category"] = "Person with Disability"

    show_beneficiary_dashboard(disability_beneficiary)
