
import streamlit as st

from utils.language import language_selector, get_language

from screens.owner_login import show_owner_login
from screens.owner_dashboard import show_owner_dashboard

from screens.beneficiary_login import show_beneficiary_login
from screens.beneficiary_dashboard import show_beneficiary_dashboard


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartRation AI",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# SESSION INITIALIZATION
# ==========================================

if "page" not in st.session_state:
    st.session_state["page"] = "home"

if "portal" not in st.session_state:
    st.session_state["portal"] = "home"


# ==========================================
# HOME PAGE TRANSLATIONS
# ==========================================

HOME_TEXT = {

    "en": {

        "title": "SmartRation AI",
        "subtitle": "Government Fair Price Shop Digital Management Portal",

        "description": (
            "A digital platform for ration stock updates, "
            "schedule management, time-slot booking and token generation."
        ),

        "select_login": "Select Login Type",

        "owner": "Shop Owner",
        "owner_description": (
            "Manage ration stock, publish schedules, "
            "monitor bookings and manage queues."
        ),
        "owner_button": "Shop Owner Login",

        "general": "General Beneficiary",
        "general_description": (
            "View available stock, check schedules "
            "and book your ration collection time."
        ),
        "general_button": "General Beneficiary Login",

        "senior": "Senior Citizen",
        "senior_description": (
            "Access schedules and booking facilities "
            "for registered senior citizens."
        ),
        "senior_button": "Senior Citizen Login",

        "disability": "Person with Disability",
        "disability_description": (
            "Access schedules and booking facilities "
            "for registered persons with disabilities."
        ),
        "disability_button": "Disability Login",

        "footer": "SmartRation AI | Digital Public Distribution System"

    },

    "kn": {

        "title": "ಸ್ಮಾರ್ಟ್ ರೇಷನ್ AI",
        "subtitle": "ಸರ್ಕಾರಿ ನ್ಯಾಯಬೆಲೆ ಅಂಗಡಿ ಡಿಜಿಟಲ್ ನಿರ್ವಹಣಾ ಪೋರ್ಟಲ್",

        "description": (
            "ಪಡಿತರ ದಾಸ್ತಾನು ನವೀಕರಣ, ವೇಳಾಪಟ್ಟಿ ನಿರ್ವಹಣೆ, "
            "ಸಮಯದ ಸ್ಲಾಟ್ ಬುಕ್ಕಿಂಗ್ ಮತ್ತು ಟೋಕನ್ ರಚನೆಗಾಗಿ ಡಿಜಿಟಲ್ ವೇದಿಕೆ."
        ),

        "select_login": "ಲಾಗಿನ್ ಪ್ರಕಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ",

        "owner": "ಅಂಗಡಿ ಮಾಲೀಕರು",
        "owner_description": (
            "ಪಡಿತರ ದಾಸ್ತಾನು ನಿರ್ವಹಿಸಿ, ವೇಳಾಪಟ್ಟಿಗಳನ್ನು ಪ್ರಕಟಿಸಿ, "
            "ಬುಕ್ಕಿಂಗ್ ಮತ್ತು ಸರತಿ ಸಾಲುಗಳನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ."
        ),
        "owner_button": "ಅಂಗಡಿ ಮಾಲೀಕರ ಲಾಗಿನ್",

        "general": "ಸಾಮಾನ್ಯ ಫಲಾನುಭವಿ",
        "general_description": (
            "ಲಭ್ಯವಿರುವ ದಾಸ್ತಾನು ವೀಕ್ಷಿಸಿ, ವೇಳಾಪಟ್ಟಿ ಪರಿಶೀಲಿಸಿ "
            "ಮತ್ತು ಪಡಿತರ ಪಡೆಯುವ ಸಮಯವನ್ನು ಬುಕ್ ಮಾಡಿ."
        ),
        "general_button": "ಸಾಮಾನ್ಯ ಫಲಾನುಭವಿ ಲಾಗಿನ್",

        "senior": "ಹಿರಿಯ ನಾಗರಿಕರು",
        "senior_description": (
            "ನೋಂದಾಯಿತ ಹಿರಿಯ ನಾಗರಿಕರಿಗಾಗಿ ವೇಳಾಪಟ್ಟಿ "
            "ಮತ್ತು ಬುಕ್ಕಿಂಗ್ ಸೌಲಭ್ಯಗಳನ್ನು ಪಡೆಯಿರಿ."
        ),
        "senior_button": "ಹಿರಿಯ ನಾಗರಿಕರ ಲಾಗಿನ್",

        "disability": "ವಿಕಲಚೇತನ ಫಲಾನುಭವಿ",
        "disability_description": (
            "ವಿಕಲಚೇತನ ಫಲಾನುಭವಿಗಳಿಗಾಗಿ ವೇಳಾಪಟ್ಟಿ "
            "ಮತ್ತು ಬುಕ್ಕಿಂಗ್ ಸೌಲಭ್ಯಗಳನ್ನು ಪಡೆಯಿರಿ."
        ),
        "disability_button": "ವಿಕಲಚೇತನರ ಲಾಗಿನ್",

        "footer": "ಸ್ಮಾರ್ಟ್ ರೇಷನ್ AI | ಡಿಜಿಟಲ್ ಸಾರ್ವಜನಿಕ ವಿತರಣಾ ವ್ಯವಸ್ಥೆ"

    },

    "hi": {

        "title": "स्मार्ट राशन AI",
        "subtitle": "सरकारी उचित मूल्य दुकान डिजिटल प्रबंधन पोर्टल",

        "description": (
            "राशन स्टॉक अपडेट, शेड्यूल प्रबंधन, "
            "समय स्लॉट बुकिंग और टोकन बनाने के लिए डिजिटल प्लेटफॉर्म।"
        ),

        "select_login": "लॉगिन प्रकार चुनें",

        "owner": "दुकान मालिक",
        "owner_description": (
            "राशन स्टॉक प्रबंधित करें, शेड्यूल प्रकाशित करें, "
            "बुकिंग और कतारों की निगरानी करें।"
        ),
        "owner_button": "दुकान मालिक लॉगिन",

        "general": "सामान्य लाभार्थी",
        "general_description": (
            "उपलब्ध स्टॉक देखें, शेड्यूल जांचें "
            "और राशन लेने का समय बुक करें।"
        ),
        "general_button": "सामान्य लाभार्थी लॉगिन",

        "senior": "वरिष्ठ नागरिक",
        "senior_description": (
            "पंजीकृत वरिष्ठ नागरिकों के लिए शेड्यूल "
            "और बुकिंग सुविधाओं का उपयोग करें।"
        ),
        "senior_button": "वरिष्ठ नागरिक लॉगिन",

        "disability": "दिव्यांग लाभार्थी",
        "disability_description": (
            "दिव्यांग लाभार्थियों के लिए शेड्यूल "
            "और बुकिंग सुविधाओं का उपयोग करें।"
        ),
        "disability_button": "दिव्यांग लॉगिन",

        "footer": "स्मार्ट राशन AI | डिजिटल सार्वजनिक वितरण प्रणाली"

    }

}


# ==========================================
# LANGUAGE HELPER
# ==========================================

def ht(key):

    language = get_language()

    selected_text = HOME_TEXT.get(
        language,
        HOME_TEXT["en"]
    )

    return selected_text.get(
        key,
        HOME_TEXT["en"].get(key, key)
    )


# ==========================================
# LANGUAGE SELECTION
# ==========================================

language_selector()


# ==========================================
# HOME PAGE
# ==========================================

def show_home():

    st.title(ht("title"))

    st.subheader(ht("subtitle"))

    st.write(ht("description"))

    st.divider()

    st.subheader(ht("select_login"))

    col1, col2 = st.columns(2)

    # ======================================
    # SHOP OWNER
    # ======================================

    with col1:

        with st.container(border=True):

            st.subheader("🏪 " + ht("owner"))

            st.write(ht("owner_description"))

            if st.button(
                ht("owner_button"),
                use_container_width=True,
                type="primary"
            ):

                st.session_state.pop(
                    "login_type",
                    None
                )

                st.session_state["page"] = "owner_login"

                st.session_state["portal"] = "owner_login"

                st.rerun()

    # ======================================
    # GENERAL BENEFICIARY
    # ======================================

    with col2:

        with st.container(border=True):

            st.subheader("👤 " + ht("general"))

            st.write(ht("general_description"))

            if st.button(
                ht("general_button"),
                use_container_width=True
            ):

                st.session_state["login_type"] = "General"

                st.session_state["page"] = "beneficiary_login"

                st.session_state["portal"] = "beneficiary_login"

                st.rerun()

    col3, col4 = st.columns(2)

    # ======================================
    # SENIOR CITIZEN
    # ======================================

    with col3:

        with st.container(border=True):

            st.subheader("👴 " + ht("senior"))

            st.write(ht("senior_description"))

            if st.button(
                ht("senior_button"),
                use_container_width=True
            ):

                st.session_state["login_type"] = "Senior Citizen"

                st.session_state["page"] = "beneficiary_login"

                st.session_state["portal"] = "beneficiary_login"

                st.rerun()

    # ======================================
    # PERSON WITH DISABILITY
    # ======================================

    with col4:

        with st.container(border=True):

            st.subheader("♿ " + ht("disability"))

            st.write(ht("disability_description"))

            if st.button(
                ht("disability_button"),
                use_container_width=True
            ):

                st.session_state["login_type"] = "Person with Disability"

                st.session_state["page"] = "beneficiary_login"

                st.session_state["portal"] = "beneficiary_login"

                st.rerun()

    st.divider()

    st.caption(ht("footer"))


# ==========================================
# PAGE ROUTING
# ==========================================

page = st.session_state.get(
    "page",
    "home"
)


if page == "home":

    show_home()


elif page == "owner_login":

    show_owner_login()


elif page == "owner_dashboard":

    show_owner_dashboard()


elif page == "beneficiary_login":

    show_beneficiary_login()


elif page == "beneficiary_dashboard":

    show_beneficiary_dashboard()


else:

    st.session_state["page"] = "home"

    st.session_state["portal"] = "home"

    st.rerun()
