
import streamlit as st


# ==========================================
# SUPPORTED LANGUAGES
# ==========================================

LANGUAGES = {
    "English": "en",
    "ಕನ್ನಡ": "kn",
    "हिन्दी": "hi"
}


# ==========================================
# TRANSLATION DICTIONARY
# ==========================================

TRANSLATIONS = {

    "en": {

        "app_name": "SmartRation AI",
        "home": "Home",
        "welcome": "Welcome to SmartRation AI",
        "portal_description": "Government Fair Price Shop Digital Management Portal",

        "owner_login": "Shop Owner Login",
        "beneficiary_login": "General Beneficiary Login",
        "senior_login": "Senior Citizen Login",
        "disability_login": "Person with Disability Login",

        "username": "Username",
        "password": "Password",
        "login": "Login",
        "logout": "Logout",

        "dashboard": "Dashboard",
        "stock_management": "Stock Management",
        "schedule_management": "Schedule Management",
        "booking_management": "Booking Management",
        "queue_management": "Queue Management",

        "beneficiary_dashboard": "Beneficiary Dashboard",
        "name": "Name",
        "bpl_number": "BPL / Ration Card Number",
        "category": "Category",

        "my_bookings": "My Bookings",
        "my_schedule": "My Schedule",
        "token": "Token",
        "date": "Date",
        "day": "Day",
        "time": "Time",
        "status": "Status",

        "waiting": "Waiting",
        "serving": "Serving",
        "completed": "Completed",
        "cancelled": "Cancelled",

        "total": "Total",
        "search": "Search",
        "refresh": "Refresh",
        "update": "Update",
        "save": "Save",

        "available_stock": "Available Stock",
        "rice": "Rice",
        "ragi": "Ragi",
        "wheat": "Wheat",
        "pulses": "Pulses / Dal",
        "soap": "Soap",
        "oil": "Cooking Oil",

        "no_bookings": "No bookings found.",
        "no_schedule": "No published schedule available.",
        "language": "Select Language",

        "session": "Session",
        "opening_time": "Opening Time",
        "closing_time": "Closing Time",

        "compulsory_items": "Compulsory Items",
        "optional_items": "Optional Items",
        "payment_status": "Payment Status",
        "additional_amount": "Additional Amount",

        "success": "Updated successfully.",
        "error": "Something went wrong."
    },


    "kn": {

        "app_name": "ಸ್ಮಾರ್ಟ್ ರೇಷನ್ AI",
        "home": "ಮುಖಪುಟ",
        "welcome": "ಸ್ಮಾರ್ಟ್ ರೇಷನ್ AI ಗೆ ಸ್ವಾಗತ",
        "portal_description": "ಸರ್ಕಾರಿ ನ್ಯಾಯಬೆಲೆ ಅಂಗಡಿ ಡಿಜಿಟಲ್ ನಿರ್ವಹಣಾ ಪೋರ್ಟಲ್",

        "owner_login": "ಅಂಗಡಿ ಮಾಲೀಕರ ಲಾಗಿನ್",
        "beneficiary_login": "ಸಾಮಾನ್ಯ ಫಲಾನುಭವಿ ಲಾಗಿನ್",
        "senior_login": "ಹಿರಿಯ ನಾಗರಿಕರ ಲಾಗಿನ್",
        "disability_login": "ವಿಕಲಚೇತನರ ಲಾಗಿನ್",

        "username": "ಬಳಕೆದಾರ ಹೆಸರು",
        "password": "ಪಾಸ್‌ವರ್ಡ್",
        "login": "ಲಾಗಿನ್",
        "logout": "ಲಾಗ್ ಔಟ್",

        "dashboard": "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "stock_management": "ದಾಸ್ತಾನು ನಿರ್ವಹಣೆ",
        "schedule_management": "ವೇಳಾಪಟ್ಟಿ ನಿರ್ವಹಣೆ",
        "booking_management": "ಬುಕಿಂಗ್ ನಿರ್ವಹಣೆ",
        "queue_management": "ಸರತಿ ಸಾಲು ನಿರ್ವಹಣೆ",

        "beneficiary_dashboard": "ಫಲಾನುಭವಿ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "name": "ಹೆಸರು",
        "bpl_number": "ಬಿಪಿಎಲ್ / ಪಡಿತರ ಚೀಟಿ ಸಂಖ್ಯೆ",
        "category": "ವರ್ಗ",

        "my_bookings": "ನನ್ನ ಬುಕಿಂಗ್‌ಗಳು",
        "my_schedule": "ನನ್ನ ವೇಳಾಪಟ್ಟಿ",
        "token": "ಟೋಕನ್",
        "date": "ದಿನಾಂಕ",
        "day": "ದಿನ",
        "time": "ಸಮಯ",
        "status": "ಸ್ಥಿತಿ",

        "waiting": "ಕಾಯುತ್ತಿದೆ",
        "serving": "ಸೇವೆ ನಡೆಯುತ್ತಿದೆ",
        "completed": "ಪೂರ್ಣಗೊಂಡಿದೆ",
        "cancelled": "ರದ್ದಾಗಿದೆ",

        "total": "ಒಟ್ಟು",
        "search": "ಹುಡುಕಿ",
        "refresh": "ಮರುಲೋಡ್",
        "update": "ನವೀಕರಿಸಿ",
        "save": "ಉಳಿಸಿ",

        "available_stock": "ಲಭ್ಯವಿರುವ ದಾಸ್ತಾನು",
        "rice": "ಅಕ್ಕಿ",
        "ragi": "ರಾಗಿ",
        "wheat": "ಗೋಧಿ",
        "pulses": "ಬೇಳೆ",
        "soap": "ಸಾಬೂನು",
        "oil": "ಅಡುಗೆ ಎಣ್ಣೆ",

        "no_bookings": "ಯಾವುದೇ ಬುಕಿಂಗ್ ಕಂಡುಬಂದಿಲ್ಲ.",
        "no_schedule": "ಪ್ರಕಟಿತ ವೇಳಾಪಟ್ಟಿ ಲಭ್ಯವಿಲ್ಲ.",
        "language": "ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",

        "session": "ಅವಧಿ",
        "opening_time": "ತೆರೆಯುವ ಸಮಯ",
        "closing_time": "ಮುಚ್ಚುವ ಸಮಯ",

        "compulsory_items": "ಕಡ್ಡಾಯ ವಸ್ತುಗಳು",
        "optional_items": "ಐಚ್ಛಿಕ ವಸ್ತುಗಳು",
        "payment_status": "ಪಾವತಿ ಸ್ಥಿತಿ",
        "additional_amount": "ಹೆಚ್ಚುವರಿ ಮೊತ್ತ",

        "success": "ಯಶಸ್ವಿಯಾಗಿ ನವೀಕರಿಸಲಾಗಿದೆ.",
        "error": "ದೋಷ ಸಂಭವಿಸಿದೆ."
    },


    "hi": {

        "app_name": "स्मार्ट राशन AI",
        "home": "मुखपृष्ठ",
        "welcome": "स्मार्ट राशन AI में आपका स्वागत है",
        "portal_description": "सरकारी उचित मूल्य दुकान डिजिटल प्रबंधन पोर्टल",

        "owner_login": "दुकान मालिक लॉगिन",
        "beneficiary_login": "सामान्य लाभार्थी लॉगिन",
        "senior_login": "वरिष्ठ नागरिक लॉगिन",
        "disability_login": "दिव्यांग व्यक्ति लॉगिन",

        "username": "उपयोगकर्ता नाम",
        "password": "पासवर्ड",
        "login": "लॉगिन",
        "logout": "लॉगआउट",

        "dashboard": "डैशबोर्ड",
        "stock_management": "स्टॉक प्रबंधन",
        "schedule_management": "समय-सारणी प्रबंधन",
        "booking_management": "बुकिंग प्रबंधन",
        "queue_management": "कतार प्रबंधन",

        "beneficiary_dashboard": "लाभार्थी डैशबोर्ड",
        "name": "नाम",
        "bpl_number": "बीपीएल / राशन कार्ड नंबर",
        "category": "श्रेणी",

        "my_bookings": "मेरी बुकिंग",
        "my_schedule": "मेरी समय-सारणी",
        "token": "टोकन",
        "date": "तारीख",
        "day": "दिन",
        "time": "समय",
        "status": "स्थिति",

        "waiting": "प्रतीक्षा में",
        "serving": "सेवा जारी है",
        "completed": "पूरा हुआ",
        "cancelled": "रद्द किया गया",

        "total": "कुल",
        "search": "खोजें",
        "refresh": "रिफ्रेश",
        "update": "अपडेट करें",
        "save": "सेव करें",

        "available_stock": "उपलब्ध स्टॉक",
        "rice": "चावल",
        "ragi": "रागी",
        "wheat": "गेहूं",
        "pulses": "दाल",
        "soap": "साबुन",
        "oil": "खाना पकाने का तेल",

        "no_bookings": "कोई बुकिंग नहीं मिली।",
        "no_schedule": "कोई प्रकाशित समय-सारणी उपलब्ध नहीं है।",
        "language": "भाषा चुनें",

        "session": "सत्र",
        "opening_time": "खुलने का समय",
        "closing_time": "बंद होने का समय",

        "compulsory_items": "अनिवार्य वस्तुएं",
        "optional_items": "वैकल्पिक वस्तुएं",
        "payment_status": "भुगतान स्थिति",
        "additional_amount": "अतिरिक्त राशि",

        "success": "सफलतापूर्वक अपडेट किया गया।",
        "error": "कुछ गलत हुआ।"
    }
}


# ==========================================
# LANGUAGE MANAGEMENT
# ==========================================

def get_language():

    if "selected_language" not in st.session_state:

        st.session_state.selected_language = "en"

    return st.session_state.selected_language


def set_language(language):

    if language in LANGUAGES.values():

        st.session_state.selected_language = language


# ==========================================
# TRANSLATION FUNCTION
# ==========================================

def t(key):

    language = get_language()

    language_data = TRANSLATIONS.get(
        language,
        TRANSLATIONS["en"]
    )

    return language_data.get(
        key,
        TRANSLATIONS["en"].get(key, key)
    )


# ==========================================
# LANGUAGE SELECTOR
# ==========================================

def language_selector():

    current_language = get_language()

    language_names = list(LANGUAGES.keys())

    language_codes = list(LANGUAGES.values())

    current_index = language_codes.index(
        current_language
    )

    selected_name = st.selectbox(
        "🌐 " + t("language"),
        language_names,
        index=current_index,
        key="global_language_selector"
    )

    selected_code = LANGUAGES[selected_name]

    if selected_code != current_language:

        set_language(selected_code)

        st.rerun()
