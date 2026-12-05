
import streamlit as st
from datetime import datetime

from utils.database import initialize_firebase
from utils.language import get_language

from screens.stock_management import show_stock_management
from screens.schedule_management import show_schedule_management
from screens.queue_management import show_queue_management


# =====================================================
# CONFIGURATION
# =====================================================

NOTIFICATION_COLLECTION = "notifications"
DEFAULT_OWNER_SHOP_ID = "SHOP001"

OWNER_SECTIONS = [
    "Dashboard",
    "Stock",
    "Schedule",
    "Queue",
    "Notifications",
    "Profile"
]


# =====================================================
# TRANSLATIONS
# =====================================================

TEXT = {
    "en": {
        "title": "Smart Ration-BPL",
        "subtitle": "Government Fair Price Shop Digital Management Portal",
        "welcome": "Welcome",
        "dashboard": "Dashboard",
        "stock": "Stock",
        "schedule": "Schedule",
        "queue": "Queue",
        "notifications": "Notifications",
        "profile": "Profile",
        "overview": "Shop Overview",
        "owner": "Shop Owner",
        "shop_id": "Shop ID",
        "role": "Role",
        "quick_actions": "Quick Actions",
        "manage_stock": "Manage Stock",
        "manage_stock_desc": "Update available ration stock and quantities.",
        "manage_schedule": "Manage Schedule",
        "manage_schedule_desc": "Create and publish distribution schedules.",
        "manage_queue": "Manage Queue",
        "manage_queue_desc": "View token holders and update queue status.",
        "manage_notifications": "Send Notifications",
        "manage_notifications_desc": "Send announcements to beneficiaries.",
        "send_notification": "Send Notification",
        "notification_title": "Notification Title",
        "notification_message": "Notification Message",
        "notification_category": "Notification Category",
        "target": "Send To",
        "all": "All Beneficiaries",
        "shop": "My Shop Beneficiaries",
        "individual": "Individual Beneficiary",
        "bpl": "BPL Number",
        "announcement": "Announcement",
        "stock_update": "Stock Update",
        "schedule_update": "Schedule Update",
        "important": "Important Notice",
        "send": "Send Notification",
        "history": "Notification History",
        "no_notifications": "No notifications sent yet.",
        "success": "Notification sent successfully!",
        "error": "Unable to send notification.",
        "required": "Please fill in all required fields.",
        "invalid_bpl": "Please enter a BPL number.",
        "profile_title": "Owner Profile",
        "logout": "Logout",
        "confirm_logout": "Are you sure you want to logout?",
        "yes_logout": "Yes, Logout",
        "cancel": "Cancel",
        "admin": "Administrator",
        "owner_role": "Shop Owner",
        "no_access": "Please login as Shop Owner/Admin.",
        "firebase_error": "Firebase connection failed.",
        "no_data": "No data available.",
        "created": "Created",
        "sent_to": "Sent To",
        "category": "Category",
        "status": "Status",
        "active": "Active",
    },

    "kn": {
        "title": "ಸ್ಮಾರ್ಟ್ ರೇಷನ್-BPL",
        "subtitle": "ಸರ್ಕಾರಿ ನ್ಯಾಯಬೆಲೆ ಅಂಗಡಿ ಡಿಜಿಟಲ್ ನಿರ್ವಹಣಾ ಪೋರ್ಟಲ್",
        "welcome": "ಸ್ವಾಗತ",
        "dashboard": "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "stock": "ದಾಸ್ತಾನು",
        "schedule": "ವೇಳಾಪಟ್ಟಿ",
        "queue": "ಸರತಿ",
        "notifications": "ಅಧಿಸೂಚನೆಗಳು",
        "profile": "ಪ್ರೊಫೈಲ್",
        "overview": "ಅಂಗಡಿಯ ವಿವರಗಳು",
        "owner": "ಅಂಗಡಿ ಮಾಲೀಕರು",
        "shop_id": "ಅಂಗಡಿ ಐಡಿ",
        "role": "ಪಾತ್ರ",
        "quick_actions": "ತ್ವರಿತ ಕಾರ್ಯಗಳು",
        "manage_stock": "ದಾಸ್ತಾನು ನಿರ್ವಹಣೆ",
        "manage_stock_desc": "ಲಭ್ಯವಿರುವ ಪಡಿತರ ಪ್ರಮಾಣವನ್ನು ನವೀಕರಿಸಿ.",
        "manage_schedule": "ವೇಳಾಪಟ್ಟಿ ನಿರ್ವಹಣೆ",
        "manage_schedule_desc": "ವಿತರಣಾ ವೇಳಾಪಟ್ಟಿಗಳನ್ನು ರಚಿಸಿ.",
        "manage_queue": "ಸರತಿ ನಿರ್ವಹಣೆ",
        "manage_queue_desc": "ಟೋಕನ್ ಪಡೆದವರ ಸ್ಥಿತಿಯನ್ನು ನವೀಕರಿಸಿ.",
        "manage_notifications": "ಅಧಿಸೂಚನೆ ಕಳುಹಿಸಿ",
        "manage_notifications_desc": "ಫಲಾನುಭವಿಗಳಿಗೆ ಪ್ರಕಟಣೆ ಕಳುಹಿಸಿ.",
        "send_notification": "ಅಧಿಸೂಚನೆ ಕಳುಹಿಸಿ",
        "notification_title": "ಅಧಿಸೂಚನೆ ಶೀರ್ಷಿಕೆ",
        "notification_message": "ಅಧಿಸೂಚನೆ ಸಂದೇಶ",
        "notification_category": "ಅಧಿಸೂಚನೆ ವರ್ಗ",
        "target": "ಯಾರಿಗೆ ಕಳುಹಿಸಬೇಕು",
        "all": "ಎಲ್ಲಾ ಫಲಾನುಭವಿಗಳು",
        "shop": "ನನ್ನ ಅಂಗಡಿಯ ಫಲಾನುಭವಿಗಳು",
        "individual": "ಒಬ್ಬ ಫಲಾನುಭವಿ",
        "bpl": "BPL ಸಂಖ್ಯೆ",
        "announcement": "ಪ್ರಕಟಣೆ",
        "stock_update": "ದಾಸ್ತಾನು ನವೀಕರಣ",
        "schedule_update": "ವೇಳಾಪಟ್ಟಿ ನವೀಕರಣ",
        "important": "ಪ್ರಮುಖ ಸೂಚನೆ",
        "send": "ಅಧಿಸೂಚನೆ ಕಳುಹಿಸಿ",
        "history": "ಅಧಿಸೂಚನೆ ಇತಿಹಾಸ",
        "no_notifications": "ಇನ್ನೂ ಯಾವುದೇ ಅಧಿಸೂಚನೆ ಕಳುಹಿಸಿಲ್ಲ.",
        "success": "ಅಧಿಸೂಚನೆ ಯಶಸ್ವಿಯಾಗಿ ಕಳುಹಿಸಲಾಗಿದೆ!",
        "error": "ಅಧಿಸೂಚನೆ ಕಳುಹಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ.",
        "required": "ದಯವಿಟ್ಟು ಎಲ್ಲಾ ಅಗತ್ಯ ವಿವರಗಳನ್ನು ಭರ್ತಿ ಮಾಡಿ.",
        "invalid_bpl": "ದಯವಿಟ್ಟು BPL ಸಂಖ್ಯೆಯನ್ನು ನಮೂದಿಸಿ.",
        "profile_title": "ಮಾಲೀಕರ ಪ್ರೊಫೈಲ್",
        "logout": "ಲಾಗ್ ಔಟ್",
        "confirm_logout": "ನೀವು ಲಾಗ್ ಔಟ್ ಮಾಡಲು ಖಚಿತವೇ?",
        "yes_logout": "ಹೌದು, ಲಾಗ್ ಔಟ್",
        "cancel": "ರದ್ದುಮಾಡಿ",
        "admin": "ನಿರ್ವಾಹಕರು",
        "owner_role": "ಅಂಗಡಿ ಮಾಲೀಕರು",
        "no_access": "ದಯವಿಟ್ಟು Shop Owner/Admin ಆಗಿ ಲಾಗಿನ್ ಮಾಡಿ.",
        "firebase_error": "Firebase ಸಂಪರ್ಕ ವಿಫಲವಾಗಿದೆ.",
        "no_data": "ಯಾವುದೇ ಮಾಹಿತಿ ಲಭ್ಯವಿಲ್ಲ.",
        "created": "ರಚಿಸಲಾಗಿದೆ",
        "sent_to": "ಕಳುಹಿಸಿದವರು",
        "category": "ವರ್ಗ",
        "status": "ಸ್ಥಿತಿ",
        "active": "ಸಕ್ರಿಯ",
    },

    "hi": {
        "title": "स्मार्ट राशन-BPL",
        "subtitle": "सरकारी उचित मूल्य दुकान डिजिटल प्रबंधन पोर्टल",
        "welcome": "स्वागत है",
        "dashboard": "डैशबोर्ड",
        "stock": "स्टॉक",
        "schedule": "समय-सारणी",
        "queue": "कतार",
        "notifications": "सूचनाएं",
        "profile": "प्रोफ़ाइल",
        "overview": "दुकान का विवरण",
        "owner": "दुकान मालिक",
        "shop_id": "दुकान आईडी",
        "role": "भूमिका",
        "quick_actions": "त्वरित कार्य",
        "manage_stock": "स्टॉक प्रबंधन",
        "manage_stock_desc": "उपलब्ध राशन स्टॉक अपडेट करें।",
        "manage_schedule": "समय-सारणी प्रबंधन",
        "manage_schedule_desc": "वितरण समय-सारणी बनाएं।",
        "manage_queue": "कतार प्रबंधन",
        "manage_queue_desc": "टोकन धारकों की स्थिति अपडेट करें।",
        "manage_notifications": "सूचनाएं भेजें",
        "manage_notifications_desc": "लाभार्थियों को घोषणाएं भेजें।",
        "send_notification": "सूचना भेजें",
        "notification_title": "सूचना शीर्षक",
        "notification_message": "सूचना संदेश",
        "notification_category": "सूचना श्रेणी",
        "target": "किसे भेजें",
        "all": "सभी लाभार्थी",
        "shop": "मेरी दुकान के लाभार्थी",
        "individual": "व्यक्तिगत लाभार्थी",
        "bpl": "BPL नंबर",
        "announcement": "घोषणा",
        "stock_update": "स्टॉक अपडेट",
        "schedule_update": "समय-सारणी अपडेट",
        "important": "महत्वपूर्ण सूचना",
        "send": "सूचना भेजें",
        "history": "सूचना इतिहास",
        "no_notifications": "अभी तक कोई सूचना नहीं भेजी गई।",
        "success": "सूचना सफलतापूर्वक भेजी गई!",
        "error": "सूचना भेजने में असमर्थ।",
        "required": "कृपया सभी आवश्यक विवरण भरें।",
        "invalid_bpl": "कृपया BPL नंबर दर्ज करें।",
        "profile_title": "मालिक प्रोफ़ाइल",
        "logout": "लॉग आउट",
        "confirm_logout": "क्या आप लॉग आउट करना चाहते हैं?",
        "yes_logout": "हां, लॉग आउट",
        "cancel": "रद्द करें",
        "admin": "प्रशासक",
        "owner_role": "दुकान मालिक",
        "no_access": "कृपया Shop Owner/Admin के रूप में लॉगिन करें।",
        "firebase_error": "Firebase कनेक्शन विफल हुआ।",
        "no_data": "कोई जानकारी उपलब्ध नहीं है।",
        "created": "बनाया गया",
        "sent_to": "भेजा गया",
        "category": "श्रेणी",
        "status": "स्थिति",
        "active": "सक्रिय",
    }
}


# =====================================================
# LANGUAGE HELPER
# =====================================================

def tr(key):

    language = get_language()

    if language not in TEXT:
        language = "en"

    return TEXT[language].get(
        key,
        TEXT["en"].get(key, key)
    )


# =====================================================
# NAVIGATION
# =====================================================

def sync_owner_navigation():

    st.session_state["owner_section"] = (
        st.session_state.get(
            "owner_horizontal_navigation",
            "Dashboard"
        )
    )


def navigate_owner(section):

    st.session_state["owner_section"] = section

    st.session_state["owner_horizontal_navigation"] = section


# =====================================================
# LOGOUT
# =====================================================

def owner_logout():

    st.session_state["owner_logged_in"] = False

    keys_to_clear = [
        "owner_username",
        "owner_role",
        "owner_id",
        "owner_shop_id",
        "owner",
        "owner_section",
        "owner_navigation",
        "owner_horizontal_navigation",
        "owner_logout_confirmation",
    ]

    for key in keys_to_clear:

        if key in st.session_state:
            del st.session_state[key]

    st.session_state["portal"] = "home"

    st.rerun()


# =====================================================
# PAGE DESIGN
# =====================================================

def apply_owner_design():

    st.markdown("""
    <style>

    [data-testid="stSidebar"] {
        display: none;
    }

    .stApp {
        background: #f5f8f6;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    .block-container {
        max-width: 1250px;
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    .main-header {
        background: linear-gradient(120deg, #064e3b, #15803d);
        padding: 22px 28px;
        border-radius: 16px;
        color: white;
        margin-bottom: 20px;
    }

    .main-header h1 {
        color: white;
        font-size: 30px;
        margin: 0;
    }

    .main-header p {
        color: #dcfce7;
        margin: 5px 0 0 0;
        font-size: 14px;
    }

    .section-heading {
        color: #14532d;
        font-size: 23px;
        font-weight: 700;
        margin-bottom: 15px;
    }

    div[role="radiogroup"] {
        gap: 8px;
    }

    div[role="radiogroup"] label {
        background: white;
        border: 1px solid #dce9df;
        border-radius: 9px;
        padding: 9px 14px;
    }

    div[role="radiogroup"] label:hover {
        border-color: #15803d;
    }

    div.stButton > button {
        min-height: 42px;
        border-radius: 9px;
        font-weight: 600;
        border: 1px solid #dce9df;
    }

    div.stButton > button[kind="primary"] {
        background: #15803d;
        border-color: #15803d;
        color: white;
    }

    div.stButton > button[kind="primary"]:hover {
        background: #166534;
        border-color: #166534;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: white;
        border: 1px solid #e2eee5;
        border-radius: 12px;
        padding: 12px;
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #e2eee5;
        padding: 16px;
        border-radius: 12px;
    }

    </style>
    """, unsafe_allow_html=True)


# =====================================================
# DASHBOARD HOME
# =====================================================

def show_dashboard_home(
    db,
    owner_name,
    owner_role,
    owner_shop_id
):

    st.markdown(
        f"### {tr('welcome')}, {owner_name} 👋"
    )

    st.caption(
        tr("subtitle")
    )

    st.markdown(
        '<div class="section-heading">⚡ Quick Actions</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.markdown(
                "### 📦 " + tr("manage_stock")
            )

            st.write(
                tr("manage_stock_desc")
            )

            st.button(
                "Open Stock",
                type="primary",
                use_container_width=True,
                key="owner_home_stock",
                on_click=navigate_owner,
                args=("Stock",)
            )

        with st.container(border=True):

            st.markdown(
                "### 📅 " + tr("manage_schedule")
            )

            st.write(
                tr("manage_schedule_desc")
            )

            st.button(
                "Open Schedule",
                type="primary",
                use_container_width=True,
                key="owner_home_schedule",
                on_click=navigate_owner,
                args=("Schedule",)
            )

    with col2:

        with st.container(border=True):

            st.markdown(
                "### 🎫 " + tr("manage_queue")
            )

            st.write(
                tr("manage_queue_desc")
            )

            st.button(
                "Open Queue",
                type="primary",
                use_container_width=True,
                key="owner_home_queue",
                on_click=navigate_owner,
                args=("Queue",)
            )

        with st.container(border=True):

            st.markdown(
                "### 🔔 " + tr("manage_notifications")
            )

            st.write(
                tr("manage_notifications_desc")
            )

            st.button(
                "Open Notifications",
                type="primary",
                use_container_width=True,
                key="owner_home_notifications",
                on_click=navigate_owner,
                args=("Notifications",)
            )


# =====================================================
# SEND OWNER NOTIFICATION
# =====================================================

def show_owner_notifications(
    db,
    owner_name,
    owner_shop_id,
    owner_role
):

    st.markdown(
        '<div class="section-heading">🔔 '
        + tr("send_notification")
        + '</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Send in-app announcements and updates to beneficiaries."
    )

    with st.form(
        "owner_notification_form",
        clear_on_submit=True
    ):

        notification_title = st.text_input(
            tr("notification_title"),
            key="owner_notification_title"
        )

        notification_message = st.text_area(
            tr("notification_message"),
            height=120,
            key="owner_notification_message"
        )

        col1, col2 = st.columns(2)

        with col1:

            category_options = {
                tr("announcement"): "Announcement",
                tr("stock_update"): "Stock Update",
                tr("schedule_update"): "Schedule Update",
                tr("important"): "Important Notice",
            }

            selected_category_label = st.selectbox(
                tr("notification_category"),
                list(category_options.keys()),
                key="owner_notification_category"
            )

            selected_category = category_options[
                selected_category_label
            ]

        with col2:

            target_options = {
                tr("all"): "all",
                tr("shop"): "shop",
                tr("individual"): "individual",
            }

            selected_target_label = st.selectbox(
                tr("target"),
                list(target_options.keys()),
                key="owner_notification_target"
            )

            target_type = target_options[
                selected_target_label
            ]

        beneficiary_bpl = ""

        if target_type == "individual":

            beneficiary_bpl = st.text_input(
                tr("bpl"),
                placeholder="Enter beneficiary BPL number",
                key="owner_notification_bpl"
            ).strip().upper()

        submitted = st.form_submit_button(
            "📨 " + tr("send"),
            type="primary",
            use_container_width=True
        )

    if submitted:

        if (
            not notification_title.strip()
            or not notification_message.strip()
        ):

            st.error(
                tr("required")
            )

        elif target_type == "individual" and not beneficiary_bpl:

            st.error(
                tr("invalid_bpl")
            )

        else:

            try:

                notification_data = {
                    "title": notification_title.strip(),
                    "message": notification_message.strip(),
                    "category": selected_category,
                    "target_type": target_type,
                    "shop_id": str(owner_shop_id or ""),
                    "beneficiary_id": "",
                    "bpl_number": "",
                    "created_at": datetime.now(),
                    "is_read": False,
                    "sender_role": owner_role,
                    "sender_name": owner_name,
                    "sender_shop_id": str(owner_shop_id or ""),
                }

                if target_type == "individual":

                    notification_data["bpl_number"] = beneficiary_bpl

                    beneficiary_query = db.collection(
                        "beneficiaries"
                    ).where(
                        "bpl_number",
                        "==",
                        beneficiary_bpl
                    ).limit(1).stream()

                    beneficiary_document = next(
                        iter(beneficiary_query),
                        None
                    )

                    if beneficiary_document is None:

                        st.error(
                            "No registered beneficiary found with this BPL number."
                        )

                        return

                    notification_data["beneficiary_id"] = (
                        beneficiary_document.id
                    )

                db.collection(
                    NOTIFICATION_COLLECTION
                ).add(
                    notification_data
                )

                st.success(
                    tr("success")
                )

                st.rerun()

            except Exception as error:

                st.error(
                    f"{tr('error')} {error}"
                )

    st.divider()

    # Notification history

    st.markdown(
        '<div class="section-heading">📜 '
        + tr("history")
        + '</div>',
        unsafe_allow_html=True
    )

    try:

        documents = db.collection(
            NOTIFICATION_COLLECTION
        ).stream()

        notifications = []

        for document in documents:

            data = document.to_dict() or {}

            sender_shop = str(
                data.get("sender_shop_id")
                or data.get("shop_id")
                or ""
            ).strip()

            is_owner_notification = (
                str(data.get("sender_role", "")).lower()
                in ["owner", "shop_owner", "admin"]
            )

            if owner_role == "admin":

                if is_owner_notification:
                    data["document_id"] = document.id
                    notifications.append(data)

            elif (
                is_owner_notification
                and sender_shop == str(owner_shop_id)
            ):

                data["document_id"] = document.id
                notifications.append(data)

        notifications.sort(
            key=lambda item: str(
                item.get("created_at", "")
            ),
            reverse=True
        )

        if not notifications:

            st.info(
                tr("no_notifications")
            )

        else:

            for notification in notifications[:30]:

                with st.container(border=True):

                    st.markdown(
                        f"### 🔔 {notification.get('title', 'Notification')}"
                    )

                    st.write(
                        notification.get("message", "")
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        st.caption(
                            f"{tr('category')}: "
                            f"{notification.get('category', '-')}"
                        )

                    with col2:

                        st.caption(
                            f"{tr('sent_to')}: "
                            f"{notification.get('target_type', 'all').title()}"
                        )

                    created_at = notification.get(
                        "created_at"
                    )

                    if hasattr(created_at, "strftime"):

                        st.caption(
                            f"{tr('created')}: "
                            f"{created_at.strftime('%d %B %Y, %I:%M %p')}"
                        )

                    elif created_at:

                        st.caption(
                            f"{tr('created')}: {created_at}"
                        )

    except Exception as error:

        st.error(
            f"Unable to load notification history: {error}"
        )


# =====================================================
# OWNER PROFILE
# =====================================================

def show_owner_profile(
    owner_name,
    owner_role,
    owner_shop_id,
    owner_data
):

    st.markdown(
        '<div class="section-heading">👤 '
        + tr("profile_title")
        + '</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.markdown(
            "### Smart Ration-BPL"
        )

        st.write(
            f"**{tr('owner')}:** {owner_name}"
        )

        st.write(
            f"**{tr('shop_id')}:** {owner_shop_id or 'Not available'}"
        )

        display_role = (
            tr("admin")
            if owner_role == "admin"
            else tr("owner_role")
        )

        st.write(
            f"**{tr('role')}:** {display_role}"
        )

        st.write(
            f"**{tr('status')}:** {tr('active')}"
        )

        email = owner_data.get("email")

        if email:

            st.write(
                f"**Email:** {email}"
            )

        phone = owner_data.get("phone")

        if phone:

            st.write(
                f"**Phone:** {phone}"
            )

    st.divider()

    st.markdown(
        '<div class="section-heading">🚪 '
        + tr("logout")
        + '</div>',
        unsafe_allow_html=True
    )

    if "owner_logout_confirmation" not in st.session_state:

        st.session_state[
            "owner_logout_confirmation"
        ] = False

    if not st.session_state["owner_logout_confirmation"]:

        if st.button(
            "🚪 " + tr("logout"),
            type="primary",
            use_container_width=True,
            key="owner_logout_button"
        ):

            st.session_state[
                "owner_logout_confirmation"
            ] = True

            st.rerun()

    else:

        st.warning(
            tr("confirm_logout")
        )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                tr("yes_logout"),
                type="primary",
                use_container_width=True,
                key="owner_confirm_logout"
            ):

                owner_logout()

        with col2:

            if st.button(
                tr("cancel"),
                use_container_width=True,
                key="owner_cancel_logout"
            ):

                st.session_state[
                    "owner_logout_confirmation"
                ] = False

                st.rerun()


# =====================================================
# MAIN OWNER DASHBOARD
# =====================================================

def show_owner_dashboard():

    # Authentication

    if not st.session_state.get(
        "owner_logged_in",
        False
    ):

        st.warning(
            tr("no_access")
        )

        return

    # Owner details

    owner_data = st.session_state.get(
        "owner",
        {}
    )

    if not isinstance(owner_data, dict):
        owner_data = {}

    owner_name = st.session_state.get(
        "owner_username",
        "Shop Owner"
    )

    owner_role = str(
        st.session_state.get("owner_role")
        or owner_data.get("role")
        or "owner"
    ).strip().lower()

    owner_shop_id = (
        st.session_state.get("owner_shop_id")
        or owner_data.get("shop_id")
    )

    if not owner_shop_id and owner_role != "admin":

        owner_shop_id = DEFAULT_OWNER_SHOP_ID

    if owner_shop_id:

        owner_shop_id = str(
            owner_shop_id
        ).strip()

    # Initialize navigation

    if st.session_state.get(
        "owner_section"
    ) not in OWNER_SECTIONS:

        st.session_state[
            "owner_section"
        ] = "Dashboard"

    if "owner_horizontal_navigation" not in st.session_state:

        st.session_state[
            "owner_horizontal_navigation"
        ] = st.session_state.get(
            "owner_section",
            "Dashboard"
        )

    # Apply design

    apply_owner_design()

    # -------------------------------------------------
    # HEADER
    # -------------------------------------------------

    current_section = st.session_state.get(
        "owner_section",
        "Dashboard"
    )

    # Stock page has its own header.

    if current_section != "Stock":

        st.markdown(f"""
        <div class="main-header">
            <h1>{tr('title')}</h1>
            <p>{tr('subtitle')}</p>
        </div>
        """, unsafe_allow_html=True)

    # -------------------------------------------------
    # HORIZONTAL NAVIGATION
    # -------------------------------------------------

    navigation_labels = {
        "Dashboard": "🏠 " + tr("dashboard"),
        "Stock": "📦 " + tr("stock"),
        "Schedule": "📅 " + tr("schedule"),
        "Queue": "🎫 " + tr("queue"),
        "Notifications": "🔔 " + tr("notifications"),
        "Profile": "👤 " + tr("profile"),
    }

    selected_section = st.radio(
        "Owner Navigation",
        OWNER_SECTIONS,
        format_func=lambda section: navigation_labels[section],
        horizontal=True,
        key="owner_horizontal_navigation",
        on_change=sync_owner_navigation,
        label_visibility="collapsed"
    )

    st.session_state[
        "owner_section"
    ] = selected_section

    st.divider()

    # -------------------------------------------------
    # FIREBASE CONNECTION
    # -------------------------------------------------

    db = initialize_firebase()

    if db is None:

        st.error(
            tr("firebase_error")
        )

        return

    # -------------------------------------------------
    # SECTION ROUTING
    # -------------------------------------------------

    current_section = st.session_state.get(
        "owner_section",
        "Dashboard"
    )

    if current_section == "Dashboard":

        show_dashboard_home(
            db,
            owner_name,
            owner_role,
            owner_shop_id
        )

    elif current_section == "Stock":

        show_stock_management()

    elif current_section == "Schedule":

        show_schedule_management()

    elif current_section == "Queue":

        show_queue_management()

    elif current_section == "Notifications":

        show_owner_notifications(
            db,
            owner_name,
            owner_shop_id,
            owner_role
        )

    elif current_section == "Profile":

        show_owner_profile(
            owner_name,
            owner_role,
            owner_shop_id,
            owner_data
        )
