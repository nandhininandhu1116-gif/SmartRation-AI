
import streamlit as st

from utils.database import initialize_firebase
from utils.language import get_language


# ==========================================
# TRANSLATIONS
# ==========================================

TEXT = {
    "en": {
        "title": "Beneficiary Login",
        "caption": "Karnataka Public Distribution System",
        "description": "Access your ration distribution details using your registered credentials.",
        "name": "Beneficiary Name",
        "name_placeholder": "Enter your registered full name",
        "bpl": "BPL / Ration Card Number",
        "bpl_placeholder": "Enter your registered BPL number",
        "login": "Login to Dashboard",
        "db_error": "Database connection failed.",
        "category_error": "This account is not registered under the selected category.",
        "inactive": "Your account is inactive. Please contact your Fair Price Shop owner.",
        "not_verified": "Your registration is not verified. Please contact your shop owner.",
        "invalid": "Invalid Name or BPL Number. Please check your registered details.",
        "success": "Login successful! Welcome to SmartRation AI.",
        "login_error": "Unable to complete login",
        "footer": "Only registered and verified beneficiaries can login.",
        "home": "Back to Home",
        "portal": "SMART RATION PORTAL",
        "step": "Enter your registered details below",
        "name_required": "Name is required.",
        "bpl_required": "BPL number is required.",
        "verify": "Verifying your details..."
    },

    "kn": {
        "title": "ಫಲಾನುಭವಿ ಲಾಗಿನ್",
        "caption": "ಕರ್ನಾಟಕ ಸಾರ್ವಜನಿಕ ವಿತರಣಾ ವ್ಯವಸ್ಥೆ",
        "description": "ನಿಮ್ಮ ನೋಂದಾಯಿತ ವಿವರಗಳನ್ನು ಬಳಸಿ ಪಡಿತರ ವಿತರಣಾ ಮಾಹಿತಿಯನ್ನು ಪಡೆಯಿರಿ.",
        "name": "ಫಲಾನುಭವಿಯ ಹೆಸರು",
        "name_placeholder": "ನೋಂದಾಯಿತ ಪೂರ್ಣ ಹೆಸರನ್ನು ನಮೂದಿಸಿ",
        "bpl": "BPL / ಪಡಿತರ ಚೀಟಿ ಸಂಖ್ಯೆ",
        "bpl_placeholder": "ನೋಂದಾಯಿತ BPL ಸಂಖ್ಯೆಯನ್ನು ನಮೂದಿಸಿ",
        "login": "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗೆ ಲಾಗಿನ್",
        "db_error": "ಡೇಟಾಬೇಸ್ ಸಂಪರ್ಕ ವಿಫಲವಾಗಿದೆ.",
        "category_error": "ಈ ಖಾತೆಯು ಆಯ್ಕೆಮಾಡಿದ ವರ್ಗಕ್ಕೆ ನೋಂದಾಯಿತವಾಗಿಲ್ಲ.",
        "inactive": "ನಿಮ್ಮ ಖಾತೆ ನಿಷ್ಕ್ರಿಯವಾಗಿದೆ. ದಯವಿಟ್ಟು ನ್ಯಾಯಬೆಲೆ ಅಂಗಡಿ ಮಾಲೀಕರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
        "not_verified": "ನಿಮ್ಮ ನೋಂದಣಿ ಪರಿಶೀಲನೆಯಾಗಿಲ್ಲ. ದಯವಿಟ್ಟು ಅಂಗಡಿ ಮಾಲೀಕರನ್ನು ಸಂಪರ್ಕಿಸಿ.",
        "invalid": "ತಪ್ಪಾದ ಹೆಸರು ಅಥವಾ BPL ಸಂಖ್ಯೆ. ದಯವಿಟ್ಟು ವಿವರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.",
        "success": "ಲಾಗಿನ್ ಯಶಸ್ವಿಯಾಗಿದೆ! SmartRation AI ಗೆ ಸ್ವಾಗತ.",
        "login_error": "ಲಾಗಿನ್ ಪೂರ್ಣಗೊಳಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ",
        "footer": "ನೋಂದಾಯಿತ ಮತ್ತು ಪರಿಶೀಲಿಸಲಾದ ಫಲಾನುಭವಿಗಳು ಮಾತ್ರ ಲಾಗಿನ್ ಆಗಬಹುದು.",
        "home": "ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ",
        "portal": "ಸ್ಮಾರ್ಟ್ ರೇಷನ್ ಪೋರ್ಟಲ್",
        "step": "ಕೆಳಗೆ ನಿಮ್ಮ ನೋಂದಾಯಿತ ವಿವರಗಳನ್ನು ನಮೂದಿಸಿ",
        "name_required": "ಹೆಸರು ಅಗತ್ಯವಿದೆ.",
        "bpl_required": "BPL ಸಂಖ್ಯೆ ಅಗತ್ಯವಿದೆ.",
        "verify": "ನಿಮ್ಮ ವಿವರಗಳನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ..."
    },

    "hi": {
        "title": "लाभार्थी लॉगिन",
        "caption": "कर्नाटक सार्वजनिक वितरण प्रणाली",
        "description": "अपने पंजीकृत विवरण का उपयोग करके राशन वितरण की जानकारी प्राप्त करें।",
        "name": "लाभार्थी का नाम",
        "name_placeholder": "अपना पंजीकृत पूरा नाम दर्ज करें",
        "bpl": "BPL / राशन कार्ड नंबर",
        "bpl_placeholder": "अपना पंजीकृत BPL नंबर दर्ज करें",
        "login": "डैशबोर्ड में लॉगिन करें",
        "db_error": "डेटाबेस कनेक्शन विफल हुआ।",
        "category_error": "यह खाता चयनित श्रेणी में पंजीकृत नहीं है।",
        "inactive": "आपका खाता निष्क्रिय है। कृपया दुकान मालिक से संपर्क करें।",
        "not_verified": "आपका पंजीकरण सत्यापित नहीं है। कृपया दुकान मालिक से संपर्क करें।",
        "invalid": "गलत नाम या BPL नंबर। कृपया विवरण जांचें।",
        "success": "लॉगिन सफल! SmartRation AI में आपका स्वागत है।",
        "login_error": "लॉगिन पूरा नहीं हो सका",
        "footer": "केवल पंजीकृत और सत्यापित लाभार्थी ही लॉगिन कर सकते हैं।",
        "home": "होम पर वापस जाएं",
        "portal": "स्मार्ट राशन पोर्टल",
        "step": "नीचे अपना पंजीकृत विवरण दर्ज करें",
        "name_required": "नाम आवश्यक है।",
        "bpl_required": "BPL नंबर आवश्यक है।",
        "verify": "आपके विवरण सत्यापित किए जा रहे हैं..."
    }
}


# ==========================================
# LANGUAGE HELPER
# ==========================================

def get_text():

    language = get_language()

    if language not in TEXT:
        language = "en"

    return TEXT[language]


# ==========================================
# CATEGORY NORMALIZATION
# ==========================================

def normalize_category(category):

    value = str(category or "").strip().casefold()

    category_mapping = {

        "general": "General",

        "senior": "Senior Citizen",
        "senior citizen": "Senior Citizen",
        "senior_citizen": "Senior Citizen",
        "elderly": "Senior Citizen",

        "person with disability": "Person with Disability",
        "person_with_disability": "Person with Disability",
        "disability": "Person with Disability",
        "disabled": "Person with Disability",
        "pwd": "Person with Disability",

        "handicapped": "Person with Disability",
        "handicap": "Person with Disability",
        "physically disabled": "Person with Disability"
    }

    return category_mapping.get(value, value)


# ==========================================
# FIREBASE BENEFICIARY VERIFICATION
# ==========================================

def verify_beneficiary(
    name,
    bpl_number,
    tr,
    expected_category="General"
):

    db = initialize_firebase()

    if db is None:
        return False, tr["db_error"]

    try:

        beneficiaries = (
            db.collection("beneficiaries")
            .where(
                "bpl_number",
                "==",
                bpl_number.strip().upper()
            )
            .stream()
        )

        for document in beneficiaries:

            data = document.to_dict() or {}

            registered_name = str(
                data.get("name", "")
            ).strip().casefold()

            entered_name = name.strip().casefold()

            if registered_name != entered_name:
                continue

            registered_category = (
                data.get("category")
                or data.get("beneficiary_type")
                or data.get("login_type")
                or "General"
            )

            registered_category = normalize_category(
                registered_category
            )

            if registered_category != normalize_category(
                expected_category
            ):
                return False, tr["category_error"]

            account_status = str(
                data.get("status", "Active")
            ).strip().casefold()

            if account_status != "active":
                return False, tr["inactive"]

            if data.get("registration_verified") is not True:
                return False, tr["not_verified"]

            beneficiary = data.copy()

            beneficiary["beneficiary_id"] = document.id
            beneficiary["category"] = registered_category

            return True, beneficiary

        return False, tr["invalid"]

    except Exception as e:

        return False, f'{tr["login_error"]}: {str(e)}'


# ==========================================
# BENEFICIARY LOGIN PAGE
# ==========================================

def show_beneficiary_login(expected_category="General"):

    tr = get_text()

    expected_category = normalize_category(
        expected_category
    )

    st.markdown("""
    <style>

    .stApp {
        background: #f5f8f6;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 900px;
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    .login-header {
        background: linear-gradient(120deg, #064e3b, #15803d);
        padding: 25px 30px;
        border-radius: 18px;
        color: white;
        margin-bottom: 28px;
        text-align: center;
        box-shadow: 0 5px 18px rgba(20,83,45,0.12);
    }

    .login-header h1 {
        color: white !important;
        font-size: 30px;
        margin: 5px 0;
        font-weight: 750;
    }

    .login-header p {
        color: #e5f5e9;
        margin: 3px 0;
        font-size: 14px;
    }

    .portal-label {
        font-size: 10px !important;
        letter-spacing: 3px;
        font-weight: 700;
        margin-top: 12px !important;
        opacity: 0.85;
    }

    .section-heading {
        color: #14532d;
        font-size: 23px;
        font-weight: 750;
        margin-bottom: 5px;
    }

    .section-caption {
        color: #64748b;
        font-size: 13px;
        margin-bottom: 20px;
    }

    div[data-testid="stTextInput"] input {
        border-radius: 9px;
        border: 1px solid #cbd5d1;
        min-height: 45px;
    }

    div[data-testid="stTextInput"] input:focus {
        border-color: #15803d;
        box-shadow: 0 0 0 1px #15803d;
    }

    div.stFormSubmitButton > button {
        background: #15803d;
        color: white;
        border: none;
        border-radius: 9px;
        min-height: 47px;
        font-weight: 650;
    }

    div.stFormSubmitButton > button:hover {
        background: #166534;
        color: white;
        border: none;
    }

    div.stButton > button {
        border-radius: 9px;
        border-color: #bbd8c4;
        color: #166534;
        min-height: 42px;
    }

    .footer-note {
        text-align: center;
        color: #64748b;
        font-size: 12px;
        padding: 12px 8px;
    }

    </style>
    """, unsafe_allow_html=True)

    # ======================================
    # HEADER
    # ======================================

    st.markdown(
        f"""
        <div class="login-header">
            <div style="font-size:42px;">🌾</div>
            <h1>SmartRation AI</h1>
            <p>{tr["caption"]}</p>
            <p class="portal-label">{tr["portal"]}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ======================================
    # CENTERED LOGIN LAYOUT
    # ======================================

    left_space, login_column, right_space = st.columns(
        [1, 2, 1]
    )

    with login_column:

        st.markdown("**Selected Category**")
        st.subheader(expected_category)

        st.markdown(
            f"""
            <div class="section-heading">
                🔐 {tr["title"]}
            </div>

            <div class="section-caption">
                {tr["description"]}
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.container(border=True):

            st.markdown(
                f"**{tr['step']}**"
            )

            with st.form(
                f"{expected_category}_beneficiary_login_form"
            ):

                name = st.text_input(
                    "👤 " + tr["name"],
                    placeholder=tr["name_placeholder"]
                )

                bpl_number = st.text_input(
                    "🪪 " + tr["bpl"],
                    placeholder=tr["bpl_placeholder"]
                )

                login_button = st.form_submit_button(
                    "🔓 " + tr["login"],
                    use_container_width=True,
                    type="primary"
                )

        # ==================================
        # LOGIN VALIDATION
        # ==================================

        if login_button:

            if not name.strip():

                st.error(tr["name_required"])

            elif not bpl_number.strip():

                st.error(tr["bpl_required"])

            else:

                with st.spinner(tr["verify"]):

                    success, result = verify_beneficiary(
                        name,
                        bpl_number,
                        tr,
                        expected_category
                    )

                if not success:

                    st.error(result)

                else:

                    st.session_state["beneficiary"] = result

                    st.session_state["beneficiary_category"] = (
                        expected_category
                    )

                    # ----------------------------------
                    # GENERAL BENEFICIARY
                    # ----------------------------------

                    if expected_category == "General":

                        st.session_state["page"] = (
                            "beneficiary_dashboard"
                        )

                        st.session_state["portal"] = "beneficiary"

                    # ----------------------------------
                    # SENIOR CITIZEN
                    # ----------------------------------

                    elif expected_category == "Senior Citizen":

                        st.session_state["page"] = (
                            "senior_dashboard"
                        )

                        st.session_state["portal"] = "senior"

                    # ----------------------------------
                    # HANDICAPPED / DISABILITY
                    # ----------------------------------

                    elif expected_category == "Person with Disability":

                        st.session_state["page"] = (
                            "disability_dashboard"
                        )

                        st.session_state["portal"] = "disability"

                    st.success(tr["success"])

                    st.rerun()

    # ======================================
    # FOOTER
    # ======================================

    st.markdown("---")

    st.markdown(
        f"""
        <div class="footer-note">
            {tr["footer"]}
        </div>
        """,
        unsafe_allow_html=True
    )

    # ======================================
    # BACK TO HOME
    # ======================================

    if st.button(
        "⬅️ " + tr["home"],
        use_container_width=True
    ):

        st.session_state.pop("login_type", None)
        st.session_state.pop("beneficiary", None)
        st.session_state.pop("beneficiary_category", None)

        st.session_state["page"] = "home"
        st.session_state["portal"] = None

        st.rerun()
