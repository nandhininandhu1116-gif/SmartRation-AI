import streamlit as st
from datetime import datetime, date, time
from io import BytesIO

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from utils.database import initialize_firebase

try:
    from utils.language import get_language
except ImportError:
    def get_language():
        return st.session_state.get("language", "en")


# =========================================================
# CONFIGURATION
# =========================================================

BOOKING_COLLECTION = "bookings"
BENEFICIARY_COLLECTION = "beneficiaries"
SCHEDULE_COLLECTION = "schedules"
NOTIFICATION_COLLECTION = "notifications"
DISTRIBUTION_COLLECTION = "distribution_records"

BOOKING_STATUSES = [
    "Booked", "Waiting", "Serving",
    "Completed", "Missed", "Cancelled"
]

NOTIFY_STATUSES = ["Waiting", "Serving", "Completed"]

SESSION_ORDER = {"Morning": 1, "Afternoon": 2}

RATION_ITEMS = {
    "Rice": "KG",
    "Ragi": "KG",
    "Wheat": "KG",
    "Pulses / Dal": "Packets",
    "Soap": "Pieces",
    "Cooking Oil": "Packets"
}


# =========================================================
# TRANSLATIONS
# =========================================================

TEXT = {
    "en": {
        "title": "Queue Management",
        "description": "Monitor beneficiary queues and update token status.",
        "summary": "Queue Summary",
        "total": "Total Bookings",
        "booked": "Booked",
        "waiting": "Waiting",
        "serving": "Serving",
        "completed": "Completed",
        "missed": "Missed",
        "cancelled": "Cancelled",
        "morning": "Morning Queue",
        "afternoon": "Afternoon Queue",
        "all": "All Queues",
        "empty": "No beneficiaries found in this queue.",
        "booking_id": "Booking ID",
        "bpl": "BPL Number",
        "category": "Category",
        "distribution_date": "Distribution Date",
        "distribution_day": "Distribution Day",
        "session": "Session",
        "time_slot": "Time Slot",
        "shop_id": "Shop ID",
        "next": "Next",
        "details": "Beneficiary Details",
        "current_status": "Current Status",
        "select_status": "Select New Status",
        "update": "Update Status",
        "success": "Status updated successfully!",
        "error": "Unable to update status",
        "updated_title": "Token Status Updated",
        "old_status": "Previous Status",
        "new_status": "Updated Status",
        "notification_sent": "Beneficiary notification saved successfully.",
        "notification_error": "Status updated, but notification could not be saved.",
        "back_queue": "Back to Queue Management",
        "serving_now": "Currently Being Served",
        "distribution_done": "Ration distribution completed",
        "no_selection": "Please select a beneficiary from the queue.",
        "family": "Family Members",
        "selected_items": "Selected Items",
        "actual_distribution": "Actual Ration Distributed",
        "confirm_completed": "Confirm Completed",
        "cancel_booking": "Confirm Cancellation",
        "excel": "Download Excel Report",
        "no_records": "No completed or cancelled records available.",
        "already_saved": "This booking has already been recorded.",
        "distribution_saved": "Distribution details saved successfully.",
        "cancel_saved": "Cancellation recorded successfully.",
        "report": "Distribution Report"
    },

    "kn": {
        "title": "ಸರದಿ ನಿರ್ವಹಣೆ",
        "description": "ಫಲಾನುಭವಿಗಳ ಸರದಿಯನ್ನು ಪರಿಶೀಲಿಸಿ ಟೋಕನ್ ಸ್ಥಿತಿಯನ್ನು ಬದಲಾಯಿಸಿ.",
        "summary": "ಸರದಿ ಸಾರಾಂಶ",
        "total": "ಒಟ್ಟು ಬುಕ್ಕಿಂಗ್",
        "booked": "ಬುಕ್ ಆಗಿದೆ",
        "waiting": "ಕಾಯುತ್ತಿದೆ",
        "serving": "ಸೇವೆ ನಡೆಯುತ್ತಿದೆ",
        "completed": "ಪೂರ್ಣಗೊಂಡಿದೆ",
        "missed": "ತಪ್ಪಿಸಿಕೊಂಡಿದೆ",
        "cancelled": "ರದ್ದಾಗಿದೆ",
        "morning": "ಬೆಳಗಿನ ಸರದಿ",
        "afternoon": "ಮಧ್ಯಾಹ್ನದ ಸರದಿ",
        "all": "ಎಲ್ಲಾ ಸರದಿಗಳು",
        "empty": "ಈ ಸರದಿಯಲ್ಲಿ ಫಲಾನುಭವಿಗಳು ಇಲ್ಲ.",
        "booking_id": "ಬುಕ್ಕಿಂಗ್ ID",
        "bpl": "BPL ಸಂಖ್ಯೆ",
        "category": "ವರ್ಗ",
        "distribution_date": "ವಿತರಣೆ ದಿನಾಂಕ",
        "distribution_day": "ವಿತರಣೆಯ ದಿನ",
        "session": "ಅವಧಿ",
        "time_slot": "ಸಮಯ",
        "shop_id": "ಅಂಗಡಿ ID",
        "next": "ಮುಂದೆ",
        "details": "ಫಲಾನುಭವಿಯ ವಿವರಗಳು",
        "current_status": "ಪ್ರಸ್ತುತ ಸ್ಥಿತಿ",
        "select_status": "ಹೊಸ ಸ್ಥಿತಿ ಆಯ್ಕೆಮಾಡಿ",
        "update": "ಸ್ಥಿತಿ ಬದಲಾಯಿಸಿ",
        "success": "ಸ್ಥಿತಿ ಯಶಸ್ವಿಯಾಗಿ ಬದಲಾಯಿಸಲಾಗಿದೆ!",
        "error": "ಸ್ಥಿತಿ ಬದಲಾಯಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ",
        "updated_title": "ಟೋಕನ್ ಸ್ಥಿತಿ ಬದಲಾಯಿಸಲಾಗಿದೆ",
        "old_status": "ಹಿಂದಿನ ಸ್ಥಿತಿ",
        "new_status": "ಹೊಸ ಸ್ಥಿತಿ",
        "notification_sent": "ಫಲಾನುಭವಿಗೆ ಅಧಿಸೂಚನೆ ಉಳಿಸಲಾಗಿದೆ.",
        "notification_error": "ಸ್ಥಿತಿ ಬದಲಾಯಿಸಲಾಗಿದೆ, ಆದರೆ ಅಧಿಸೂಚನೆ ಉಳಿಸಲಾಗಲಿಲ್ಲ.",
        "back_queue": "ಸರದಿ ನಿರ್ವಹಣೆಗೆ ಹಿಂತಿರುಗಿ",
        "serving_now": "ಪ್ರಸ್ತುತ ಸೇವೆ ನಡೆಯುತ್ತಿದೆ",
        "distribution_done": "ರೇಷನ್ ವಿತರಣೆ ಪೂರ್ಣಗೊಂಡಿದೆ",
        "no_selection": "ಸರದಿಯಿಂದ ಫಲಾನುಭವಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "family": "ಕುಟುಂಬದ ಸದಸ್ಯರು",
        "selected_items": "ಆಯ್ಕೆ ಮಾಡಿದ ವಸ್ತುಗಳು",
        "actual_distribution": "ನಿಜವಾಗಿ ವಿತರಿಸಿದ ರೇಷನ್",
        "confirm_completed": "ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿ",
        "cancel_booking": "ರದ್ದತಿಯನ್ನು ಖಚಿತಪಡಿಸಿ",
        "excel": "Excel ವರದಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ",
        "no_records": "ಪೂರ್ಣಗೊಂಡ ಅಥವಾ ರದ್ದಾದ ದಾಖಲೆಗಳು ಲಭ್ಯವಿಲ್ಲ.",
        "already_saved": "ಈ ಬುಕ್ಕಿಂಗ್ ಈಗಾಗಲೇ ದಾಖಲಿಸಲಾಗಿದೆ.",
        "distribution_saved": "ವಿತರಣೆಯ ವಿವರಗಳನ್ನು ಉಳಿಸಲಾಗಿದೆ.",
        "cancel_saved": "ರದ್ದತಿ ದಾಖಲಿಸಲಾಗಿದೆ.",
        "report": "ವಿತರಣೆ ವರದಿ"
    },

    "hi": {
        "title": "कतार प्रबंधन",
        "description": "लाभार्थियों की कतार देखें और टोकन की स्थिति बदलें।",
        "summary": "कतार सारांश",
        "total": "कुल बुकिंग",
        "booked": "बुक किया गया",
        "waiting": "प्रतीक्षा में",
        "serving": "सेवा जारी",
        "completed": "पूरा हुआ",
        "missed": "छूट गया",
        "cancelled": "रद्द किया गया",
        "morning": "सुबह की कतार",
        "afternoon": "दोपहर की कतार",
        "all": "सभी कतारें",
        "empty": "इस कतार में कोई लाभार्थी नहीं है।",
        "booking_id": "बुकिंग ID",
        "bpl": "BPL नंबर",
        "category": "श्रेणी",
        "distribution_date": "वितरण दिनांक",
        "distribution_day": "वितरण दिवस",
        "session": "सत्र",
        "time_slot": "समय",
        "shop_id": "दुकान ID",
        "next": "आगे",
        "details": "लाभार्थी विवरण",
        "current_status": "वर्तमान स्थिति",
        "select_status": "नई स्थिति चुनें",
        "update": "स्थिति अपडेट करें",
        "success": "स्थिति सफलतापूर्वक अपडेट हुई!",
        "error": "स्थिति अपडेट नहीं हो सकी",
        "updated_title": "टोकन स्थिति अपडेट हुई",
        "old_status": "पिछली स्थिति",
        "new_status": "नई स्थिति",
        "notification_sent": "लाभार्थी के लिए सूचना सेव हुई।",
        "notification_error": "स्थिति अपडेट हुई, लेकिन सूचना सेव नहीं हो सकी।",
        "back_queue": "कतार प्रबंधन पर वापस जाएं",
        "serving_now": "वर्तमान में सेवा दी जा रही है",
        "distribution_done": "राशन वितरण पूरा हुआ",
        "no_selection": "कृपया कतार से लाभार्थी चुनें।",
        "family": "परिवार के सदस्य",
        "selected_items": "चुनी गई वस्तुएं",
        "actual_distribution": "वास्तव में वितरित राशन",
        "confirm_completed": "पूरा होने की पुष्टि करें",
        "cancel_booking": "रद्द करने की पुष्टि करें",
        "excel": "Excel रिपोर्ट डाउनलोड करें",
        "no_records": "कोई पूर्ण या रद्द रिकॉर्ड उपलब्ध नहीं है।",
        "report": "वितरण रिपोर्ट"
    }
}


def get_queue_language():
    try:
        language = get_language()
        if language in TEXT:
            return language
    except Exception:
        pass

    language = st.session_state.get("language", "en")
    return language if language in TEXT else "en"


def tr(key):
    language = get_queue_language()
    return TEXT[language].get(key, TEXT["en"].get(key, key))


# =========================================================
# HELPERS
# =========================================================

def first_value(data, keys, default=""):
    if not isinstance(data, dict):
        return default

    for key in keys:
        value = data.get(key)
        if value is not None and value != "":
            return value

    return default


def normalize_status(status):
    value = str(status or "Booked").strip().lower()

    status_map = {
        "booked": "Booked",
        "booking": "Booked",
        "waiting": "Waiting",
        "pending": "Waiting",
        "serving": "Serving",
        "in progress": "Serving",
        "in_progress": "Serving",
        "completed": "Completed",
        "complete": "Completed",
        "done": "Completed",
        "missed": "Missed",
        "absent": "Missed",
        "cancelled": "Cancelled",
        "canceled": "Cancelled"
    }

    return status_map.get(value, "Booked")


def normalize_session(value):
    value = str(value or "").strip().lower()

    if "morning" in value:
        return "Morning"

    if "afternoon" in value:
        return "Afternoon"

    return "Morning"


def normalize_category(value):
    value = str(value or "General").strip().lower()

    if "senior" in value:
        return "Senior Citizen"

    if "disability" in value or "disabled" in value:
        return "Person with Disability"

    if "pregnant" in value:
        return "Pregnant Woman"

    return "General"


def parse_date(value):
    if isinstance(value, datetime):
        return value.date()

    if isinstance(value, date):
        return value

    if hasattr(value, "to_datetime"):
        try:
            return value.to_datetime().date()
        except Exception:
            pass

    if isinstance(value, str):
        for fmt in ["%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d"]:
            try:
                return datetime.strptime(value.strip(), fmt).date()
            except ValueError:
                continue

    return None


def format_date(value):
    parsed = parse_date(value)
    if parsed:
        return parsed.strftime("%d %B %Y")
    return str(value or "Not available")


def parse_time(value):
    if isinstance(value, datetime):
        return value.strftime("%I:%M %p")

    if isinstance(value, time):
        return value.strftime("%I:%M %p")

    if isinstance(value, str):
        for fmt in ["%I:%M %p", "%H:%M", "%H:%M:%S", "%I:%M:%S %p"]:
            try:
                return datetime.strptime(value.strip(), fmt).strftime("%I:%M %p")
            except ValueError:
                continue

    return str(value or "Not available")


def get_time_slot(booking, schedule=None):
    schedule = schedule or {}

    start = first_value(
        booking,
        ["start_time", "slot_start", "from_time"],
        first_value(schedule, ["start_time", "start", "from_time"], "")
    )

    end = first_value(
        booking,
        ["end_time", "slot_end", "to_time"],
        first_value(schedule, ["end_time", "end", "to_time"], "")
    )

    if start and end:
        return f"{parse_time(start)} - {parse_time(end)}"

    return str(first_value(
        booking,
        ["time_slot", "slot", "time"],
        first_value(schedule, ["time_slot"], "Not available")
    ))


def extract_selected_items(booking):
    selected = first_value(
        booking,
        ["selected_items", "items", "ration_items", "selected_ration"],
        []
    )

    if isinstance(selected, dict):
        return ", ".join(
            str(key) for key, value in selected.items() if value
        )

    if isinstance(selected, (list, tuple, set)):
        return ", ".join(str(item) for item in selected)

    if selected:
        return str(selected)

    return ""


# =========================================================
# AUTOMATIC RATION QUANTITY CALCULATION
# =========================================================

def get_auto_quantities(booking):
    try:
        family_members = int(float(booking.get("family_members", 0)))
    except (TypeError, ValueError):
        family_members = 0

    selected_items = booking.get("selected_items_display", "")
    selected_text = str(selected_items).lower()

    quantities = {
        "Rice": family_members * 10,
        "Ragi": 10,
        "Wheat": 0,
        "Pulses / Dal": 0,
        "Soap": 0,
        "Cooking Oil": 0
    }

    if "wheat" in selected_text:
        quantities["Wheat"] = 1

    if "soap" in selected_text:
        quantities["Soap"] = 2

    if "pulses" in selected_text or "dal" in selected_text:
        quantities["Pulses / Dal"] = 1

    if "oil" in selected_text:
        quantities["Cooking Oil"] = 1

    return quantities


# =========================================================
# FIRESTORE LOADERS
# =========================================================

def load_beneficiary_lookup(db):
    lookup = {}

    try:
        docs = db.collection(BENEFICIARY_COLLECTION).stream()

        for doc in docs:
            data = doc.to_dict() or {}
            data["document_id"] = doc.id

            bpl = str(first_value(
                data, ["bpl_number", "bpl", "bpl_no"], ""
            )).strip()

            if bpl:
                lookup[bpl] = data

            lookup[doc.id] = data

    except Exception as e:
        st.warning(f"Could not load beneficiary details: {e}")

    return lookup


def load_schedule_lookup(db):
    lookup = {}

    try:
        docs = db.collection(SCHEDULE_COLLECTION).stream()

        for doc in docs:
            data = doc.to_dict() or {}
            data["document_id"] = doc.id
            lookup[doc.id] = data

            schedule_id = first_value(data, ["schedule_id", "id"], "")
            if schedule_id:
                lookup[str(schedule_id)] = data

    except Exception as e:
        st.warning(f"Could not load schedule details: {e}")

    return lookup


def load_bookings(db):
    bookings = []

    try:
        docs = db.collection(BOOKING_COLLECTION).stream()

        for doc in docs:
            data = doc.to_dict() or {}
            data["document_id"] = doc.id
            data["status"] = normalize_status(data.get("status", "Booked"))
            bookings.append(data)

    except Exception as e:
        st.error(f"Unable to load bookings: {e}")

    return bookings


def enrich_booking(booking, beneficiary_lookup, schedule_lookup):
    item = booking.copy()

    bpl = str(first_value(
        item, ["bpl_number", "bpl", "bpl_no"], ""
    )).strip()

    beneficiary_id = str(first_value(
        item, ["beneficiary_id", "user_id"], ""
    ))

    beneficiary = beneficiary_lookup.get(bpl, {})

    if not beneficiary and beneficiary_id:
        beneficiary = beneficiary_lookup.get(beneficiary_id, {})

    schedule_id = str(first_value(
        item, ["schedule_id", "distribution_schedule_id"], ""
    ))

    schedule = schedule_lookup.get(schedule_id, {})

    item["name"] = first_value(
        item,
        ["beneficiary_name", "name", "user_name"],
        first_value(
            beneficiary,
            ["name", "full_name", "beneficiary_name"],
            "Unknown Beneficiary"
        )
    )

    item["beneficiary_id"] = (
        beneficiary_id or beneficiary.get("document_id", "")
    )

    item["bpl_number"] = bpl or first_value(
        beneficiary, ["bpl_number", "bpl", "bpl_no"], "Not available"
    )

    item["family_members"] = first_value(
        beneficiary,
        ["family_members", "family_members_count", "members_count", "total_members"],
        first_value(
            item,
            ["family_members", "family_members_count", "members_count", "total_members"],
            0
        )
    )

    item["category"] = normalize_category(first_value(
        item,
        ["category", "beneficiary_category", "priority"],
        first_value(beneficiary, ["category", "beneficiary_category"], "General")
    ))

    item["token"] = first_value(
        item, ["token", "token_number", "ticket_number"], "Not available"
    )

    item["session"] = normalize_session(first_value(
        item,
        ["session", "distribution_session"],
        first_value(schedule, ["session", "distribution_session"], "Morning")
    ))

    item["distribution_date"] = first_value(
        item,
        ["distribution_date", "schedule_date", "booking_date", "date"],
        first_value(schedule, ["distribution_date", "schedule_date", "date"], None)
    )

    item["distribution_day"] = first_value(
        item,
        ["distribution_day", "day"],
        first_value(schedule, ["distribution_day", "day"], "Not available")
    )

    item["time_slot_display"] = get_time_slot(item, schedule)

    item["shop_id"] = first_value(
        item,
        ["shop_id", "fair_price_shop_id"],
        first_value(beneficiary, ["shop_id"], "SHOP001")
    )

    item["selected_items_display"] = extract_selected_items(item)
    item["status"] = normalize_status(item.get("status", "Booked"))

    return item


def sort_bookings(bookings):
    def sort_key(item):
        distribution_date = parse_date(item.get("distribution_date"))

        return (
            distribution_date or date.max,
            SESSION_ORDER.get(item.get("session"), 3),
            str(item.get("token", ""))
        )

    return sorted(bookings, key=sort_key)


# =========================================================
# MULTILINGUAL NOTIFICATIONS
# =========================================================

def get_notification_translations(booking, new_status):
    name = booking.get("name", "Beneficiary")
    token = booking.get("token", "Not available")

    messages = {
        "Waiting": {
            "en": {
                "title": "Token Waiting",
                "message": f"Hello {name}, your token {token} is waiting. Please wait for your turn."
            },
            "kn": {
                "title": "ಟೋಕನ್ ಕಾಯುತ್ತಿದೆ",
                "message": f"ನಮಸ್ಕಾರ {name}, ನಿಮ್ಮ ಟೋಕನ್ {token} ಕಾಯುತ್ತಿದೆ. ದಯವಿಟ್ಟು ನಿಮ್ಮ ಸರದಿಗಾಗಿ ಕಾಯಿರಿ."
            },
            "hi": {
                "title": "टोकन प्रतीक्षा में है",
                "message": f"नमस्ते {name}, आपका टोकन {token} प्रतीक्षा में है। कृपया अपनी बारी का इंतजार करें।"
            }
        },

        "Serving": {
            "en": {
                "title": "Your Turn Has Arrived",
                "message": f"Hello {name}, your token {token} is now being served. Please collect your ration."
            },
            "kn": {
                "title": "ನಿಮ್ಮ ಸರದಿ ಬಂದಿದೆ",
                "message": f"ನಮಸ್ಕಾರ {name}, ನಿಮ್ಮ ಟೋಕನ್ {token} ಗೆ ಈಗ ಸೇವೆ ನೀಡಲಾಗುತ್ತಿದೆ. ದಯವಿಟ್ಟು ನಿಮ್ಮ ರೇಷನ್ ಪಡೆಯಿರಿ."
            },
            "hi": {
                "title": "आपकी बारी आ गई है",
                "message": f"नमस्ते {name}, आपके टोकन {token} की सेवा शुरू हो गई है। कृपया अपना राशन प्राप्त करें।"
            }
        },

        "Completed": {
            "en": {
                "title": "Ration Collection Completed",
                "message": f"Hello {name}, your ration collection for token {token} has been completed successfully."
            },
            "kn": {
                "title": "ರೇಷನ್ ವಿತರಣೆ ಪೂರ್ಣಗೊಂಡಿದೆ",
                "message": f"ನಮಸ್ಕಾರ {name}, ನಿಮ್ಮ ಟೋಕನ್ {token} ರೇಷನ್ ವಿತರಣೆ ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿದೆ."
            },
            "hi": {
                "title": "राशन वितरण पूरा हुआ",
                "message": f"नमस्ते {name}, आपके टोकन {token} का राशन वितरण सफलतापूर्वक पूरा हो गया है।"
            }
        }
    }

    return messages.get(new_status, {})


def save_status_notification(db, booking, old_status, new_status):
    if new_status not in NOTIFY_STATUSES:
        return

    translations = get_notification_translations(booking, new_status)

    if not translations:
        return

    english = translations["en"]

    beneficiary_id = str(booking.get("beneficiary_id", ""))
    bpl_number = str(booking.get("bpl_number", ""))

    notification_data = {
        "title": english["title"],
        "message": english["message"],
        "translations": translations,
        "type": "queue_status",
        "notification_type": "queue_status",
        "category": "General",
        "target_type": "individual",
        "beneficiary_id": beneficiary_id,
        "user_id": beneficiary_id,
        "bpl_number": bpl_number,
        "shop_id": str(booking.get("shop_id", "SHOP001")),
        "booking_id": booking.get("document_id", ""),
        "token": str(booking.get("token", "Not available")),
        "old_status": old_status,
        "status": new_status,
        "is_read": False,
        "read": False,
        "created_at": datetime.now()
    }

    db.collection(NOTIFICATION_COLLECTION).add(notification_data)


# =========================================================
# SAVE COMPLETED / CANCELLED RECORD
# =========================================================

def save_distribution_record(db, booking, final_status, quantities=None):
    booking_id = booking.get("document_id")

    if not booking_id:
        raise ValueError("Booking document ID is missing.")

    record_ref = db.collection(
        DISTRIBUTION_COLLECTION
    ).document(booking_id)

    existing = record_ref.get()

    if existing.exists:
        raise ValueError("This booking has already been recorded.")

    quantities = quantities or {}

    record = {
        "booking_id": booking_id,
        "token": str(booking.get("token", "")),
        "name": booking.get("name", ""),
        "bpl_number": booking.get("bpl_number", ""),
        "family_members": booking.get("family_members", 0),
        "category": booking.get("category", "General"),
        "shop_id": str(booking.get("shop_id", "SHOP001")),
        "distribution_date": str(booking.get("distribution_date", "")),
        "distribution_day": booking.get("distribution_day", ""),
        "session": booking.get("session", ""),
        "time_slot": booking.get("time_slot_display", ""),
        "selected_items": booking.get("selected_items_display", ""),
        "status": final_status,
        "distributed_quantities": quantities,
        "recorded_at": datetime.now()
    }

    for item in RATION_ITEMS:
        record[item] = quantities.get(item, 0)

    record_ref.set(record)

    db.collection(BOOKING_COLLECTION).document(
        booking_id
    ).update({
        "status": final_status,
        "updated_at": datetime.now(),
        "distribution_recorded": True
    })


# =========================================================
# UPDATE NON-TERMINAL STATUS
# =========================================================

def update_booking_status(db, booking, new_status):
    document_id = booking.get("document_id")

    if not document_id:
        raise ValueError("Booking document ID is missing.")

    old_status = normalize_status(booking.get("status", "Booked"))
    new_status = normalize_status(new_status)

    if new_status in ["Completed", "Cancelled"]:
        raise ValueError(
            "Use the confirmation process for Completed or Cancelled."
        )

    if old_status == new_status:
        return False

    db.collection(BOOKING_COLLECTION).document(document_id).update({
        "status": new_status,
        "updated_at": datetime.now()
    })

    notification_saved = True
    notification_error = ""

    if new_status in NOTIFY_STATUSES:
        try:
            save_status_notification(
                db, booking, old_status, new_status
            )
        except Exception as e:
            notification_saved = False
            notification_error = str(e)

    st.session_state["queue_update_result"] = {
        "name": booking.get("name", "Unknown Beneficiary"),
        "token": booking.get("token", "Not available"),
        "bpl_number": booking.get("bpl_number", "Not available"),
        "old_status": old_status,
        "new_status": new_status,
        "booking_id": document_id,
        "notification_saved": notification_saved,
        "notification_required": new_status in NOTIFY_STATUSES,
        "notification_error": notification_error
    }

    st.session_state["queue_page"] = "updated"

    return True


# =========================================================
# COMPLETED / CANCELLED CONFIRMATION
# =========================================================

def confirm_completed(db, booking, quantities=None):
    # Use automatically calculated quantities if none are supplied.
    if quantities is None:
        quantities = get_auto_quantities(booking)

    save_distribution_record(
        db,
        booking,
        "Completed",
        quantities
    )

    try:
        save_status_notification(
            db,
            booking,
            normalize_status(booking.get("status")),
            "Completed"
        )
        notification_saved = True
    except Exception:
        notification_saved = False

    st.session_state["queue_update_result"] = {
        "name": booking.get("name", ""),
        "token": booking.get("token", ""),
        "old_status": normalize_status(booking.get("status")),
        "new_status": "Completed",
        "booking_id": booking.get("document_id", ""),
        "notification_required": True,
        "notification_saved": notification_saved
    }

    st.session_state["queue_page"] = "updated"


def confirm_cancelled(db, booking):
    zero_quantities = {
        item: 0 for item in RATION_ITEMS
    }

    save_distribution_record(
        db,
        booking,
        "Cancelled",
        zero_quantities
    )

    st.session_state["queue_update_result"] = {
        "name": booking.get("name", ""),
        "token": booking.get("token", ""),
        "old_status": normalize_status(booking.get("status")),
        "new_status": "Cancelled",
        "booking_id": booking.get("document_id", ""),
        "notification_required": False,
        "notification_saved": True
    }

    st.session_state["queue_page"] = "updated"


# =========================================================
# EXCEL REPORT
# =========================================================

def load_distribution_records(db, shop_id=None, is_admin=False):
    records = []
    beneficiary_lookup = load_beneficiary_lookup(db)

    docs = db.collection(DISTRIBUTION_COLLECTION).stream()

    for doc in docs:
        data = doc.to_dict() or {}
        data["document_id"] = doc.id

        if not is_admin:
            if str(data.get("shop_id", "")) != str(shop_id):
                continue

        bpl = str(first_value(
            data,
            ["bpl_number", "bpl", "bpl_no"],
            ""
        )).strip()

        beneficiary = beneficiary_lookup.get(bpl, {})

        if not beneficiary:
            beneficiary_id = str(data.get("beneficiary_id", ""))
            if beneficiary_id:
                beneficiary = beneficiary_lookup.get(beneficiary_id, {})

        family_count = first_value(
            beneficiary,
            [
                "family_members",
                "family_members_count",
                "members_count",
                "total_members"
            ],
            first_value(
                data,
                [
                    "family_members",
                    "family_members_count",
                    "members_count",
                    "total_members"
                ],
                0
            )
        )

        data["family_members"] = family_count
        records.append(data)

    records.sort(
        key=lambda x: str(x.get("recorded_at", "")),
        reverse=True
    )

    return records


def create_excel_report(records):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Ration Distribution"

    headers = [
        "Date",
        "Name",
        "BPL Number",
        "Family Members",
        "Token",
        "Category",
        "Shop ID",
        "Distribution Day",
        "Session",
        "Selected Items",
        "Rice Distributed (KG)",
        "Ragi Distributed (KG)",
        "Wheat Distributed (KG)",
        "Pulses / Dal (Packets)",
        "Soap (Pieces)",
        "Cooking Oil (Packets)",
        "Final Status",
        "Booking ID"
    ]

    sheet.append(headers)

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            start_color="15803D",
            end_color="15803D",
            fill_type="solid"
        )
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    for record in records:
        quantities = record.get("distributed_quantities", {}) or {}

        sheet.append([
            str(record.get("distribution_date", "")),
            record.get("name", ""),
            record.get("bpl_number", ""),
            record.get("family_members", 0),
            record.get("token", ""),
            record.get("category", ""),
            record.get("shop_id", ""),
            record.get("distribution_day", ""),
            record.get("session", ""),
            record.get("selected_items", ""),
            quantities.get("Rice", 0),
            quantities.get("Ragi", 0),
            quantities.get("Wheat", 0),
            quantities.get("Pulses / Dal", 0),
            quantities.get("Soap", 0),
            quantities.get("Cooking Oil", 0),
            record.get("status", ""),
            record.get("booking_id", record.get("document_id", ""))
        ])

    for row in range(2, sheet.max_row + 1):
        sheet.cell(row=row, column=4).number_format = "0"

    for column_cells in sheet.columns:
        max_length = 0
        column_letter = get_column_letter(column_cells[0].column)

        for cell in column_cells:
            try:
                max_length = max(
                    max_length,
                    len(str(cell.value or ""))
                )
            except Exception:
                pass

        sheet.column_dimensions[column_letter].width = min(
            max(max_length + 3, 14),
            35
        )

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions
    sheet.row_dimensions[1].height = 30

    output = BytesIO()
    workbook.save(output)
    output.seek(0)

    return output.getvalue()


def show_excel_report(db, shop_id, is_admin):
    st.subheader(f"📊 {tr('report')}")

    try:
        records = load_distribution_records(
            db,
            shop_id,
            is_admin
        )

        if not records:
            st.info(tr("no_records"))
            return

        completed_count = sum(
            1 for record in records
            if record.get("status") == "Completed"
        )

        cancelled_count = sum(
            1 for record in records
            if record.get("status") == "Cancelled"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", len(records))
        col2.metric("Completed", completed_count)
        col3.metric("Cancelled", cancelled_count)

        col1, col2 = st.columns(2)

        with col1:
            if st.button(
                "👁️ View Report",
                use_container_width=True,
                key="view_distribution_report"
            ):
                st.session_state["show_distribution_report"] = (
                    not st.session_state.get(
                        "show_distribution_report", False
                    )
                )

        with col2:
            excel_data = create_excel_report(records)

            st.download_button(
                label=f"📥 {tr('excel')}",
                data=excel_data,
                file_name=f"Ration_Distribution_Report_{date.today()}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )

        if st.session_state.get("show_distribution_report", False):
            st.divider()
            st.markdown("### Distribution Records")

            report_rows = []

            for record in records:
                quantities = record.get(
                    "distributed_quantities", {}
                ) or {}

                report_rows.append({
                    "Date": str(record.get("distribution_date", "")),
                    "Name": record.get("name", ""),
                    "BPL Number": record.get("bpl_number", ""),
                    "Family Members": record.get("family_members", 0),
                    "Token": record.get("token", ""),
                    "Category": record.get("category", ""),
                    "Selected Items": record.get("selected_items", ""),
                    "Rice (KG)": quantities.get("Rice", 0),
                    "Ragi (KG)": quantities.get("Ragi", 0),
                    "Wheat (KG)": quantities.get("Wheat", 0),
                    "Pulses (Packets)": quantities.get("Pulses / Dal", 0),
                    "Soap (Pieces)": quantities.get("Soap", 0),
                    "Oil (Packets)": quantities.get("Cooking Oil", 0),
                    "Status": record.get("status", "")
                })

            st.dataframe(
                report_rows,
                use_container_width=True,
                hide_index=True
            )

    except Exception as e:
        st.error(f"Unable to create Excel report: {e}")


# =========================================================
# BENEFICIARY DETAILS PAGE
# =========================================================

def show_beneficiary_details_page(db):
    booking = st.session_state.get("queue_selected_booking")

    if not booking:
        st.warning(tr("no_selection"))

        if st.button(tr("back_queue"), use_container_width=True):
            st.session_state["queue_page"] = "main"
            st.rerun()

        return

    st.title(f"🎫 {tr('details')}")
    st.markdown(f"## Token: {booking.get('token', 'Not available')}")

    with st.container(border=True):
        st.subheader(f"👤 {booking.get('name', 'Unknown Beneficiary')}")

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"**{tr('bpl')}:** {booking.get('bpl_number', '')}")
            st.write(f"**{tr('category')}:** {booking.get('category', '')}")
            st.write(f"**{tr('shop_id')}:** {booking.get('shop_id', '')}")
            st.write(f"**{tr('family')}:** {booking.get('family_members', 0)}")

        with col2:
            st.write(f"**{tr('distribution_date')}:** {format_date(booking.get('distribution_date'))}")
            st.write(f"**{tr('distribution_day')}:** {booking.get('distribution_day', '')}")
            st.write(f"**{tr('session')}:** {booking.get('session', '')}")
            st.write(f"**{tr('time_slot')}:** {booking.get('time_slot_display', '')}")

        st.write(f"**{tr('booking_id')}:** {booking.get('document_id', '')}")
        st.write(f"**{tr('selected_items')}:** {booking.get('selected_items_display', 'Not available')}")

        st.divider()

        current_status = normalize_status(booking.get("status", "Booked"))

        st.write(f"**{tr('current_status')}:** {current_status}")

        selected_status = st.selectbox(
            tr("select_status"),
            BOOKING_STATUSES,
            index=BOOKING_STATUSES.index(current_status),
            key=f"detail_status_{booking.get('document_id')}"
        )

        # -------------------------------------------------
        # AUTOMATIC COMPLETED DISTRIBUTION
        # -------------------------------------------------

        if selected_status == "Completed" and current_status != "Completed":

            st.divider()
            st.subheader(f"📦 {tr('actual_distribution')}")

            st.info(
                "Ration quantities are automatically calculated "
                "using family members and selected items."
            )

            quantities = get_auto_quantities(booking)

            st.markdown("#### Automatic Distribution Quantity")

            for item, unit in RATION_ITEMS.items():
                st.write(
                    f"**{item}:** {quantities[item]} {unit}"
                )

            st.caption(
                "Rice = 10 KG per family member | "
                "Ragi = 10 KG per family | "
                "Wheat = 1 KG | Soap = 2 pieces | "
                "Pulses = 1 packet | Oil = 1 packet"
            )

            if st.button(
                f"✅ {tr('confirm_completed')}",
                use_container_width=True,
                type="primary",
                key=f"confirm_completed_{booking.get('document_id')}"
            ):
                try:
                    confirm_completed(
                        db,
                        booking,
                        quantities
                    )
                    st.success(tr("distribution_saved"))
                    st.rerun()

                except Exception as e:
                    st.error(f"{tr('error')}: {e}")

        # -------------------------------------------------
        # CANCEL BOOKING
        # -------------------------------------------------

        elif selected_status == "Cancelled" and current_status != "Cancelled":

            st.warning(
                "This booking will be marked Cancelled. "
                "No ration quantities will be recorded as distributed."
            )

            if st.button(
                f"❌ {tr('cancel_booking')}",
                type="primary",
                use_container_width=True
            ):
                try:
                    confirm_cancelled(db, booking)
                    st.success("Cancellation recorded successfully.")
                    st.rerun()

                except Exception as e:
                    st.error(f"{tr('error')}: {e}")

        # -------------------------------------------------
        # UPDATE OTHER STATUSES
        # -------------------------------------------------

        elif selected_status not in ["Completed", "Cancelled"]:

            col1, col2 = st.columns(2)

            with col1:
                if st.button(
                    f"⬅️ {tr('back_queue')}",
                    use_container_width=True
                ):
                    st.session_state["queue_page"] = "main"
                    st.session_state.pop("queue_selected_booking", None)
                    st.rerun()

            with col2:
                if st.button(
                    f"✅ {tr('update')}",
                    use_container_width=True,
                    type="primary",
                    disabled=(selected_status == current_status)
                ):
                    try:
                        updated = update_booking_status(
                            db,
                            booking,
                            selected_status
                        )

                        if updated:
                            st.rerun()

                    except Exception as e:
                        st.error(f"{tr('error')}: {e}")


# =========================================================
# UPDATED STATUS PAGE
# =========================================================

def show_status_updated_page():
    result = st.session_state.get("queue_update_result", {})

    st.title(f"✅ {tr('updated_title')}")

    if not result:
        st.info("No recent status update found.")

        if st.button(tr("back_queue"), use_container_width=True):
            st.session_state["queue_page"] = "main"
            st.rerun()

        return

    st.success(tr("success"))

    with st.container(border=True):
        st.markdown(f"## 🎫 {result.get('token', 'Not available')}")
        st.subheader(f"👤 {result.get('name', 'Unknown Beneficiary')}")

        col1, col2 = st.columns(2)

        with col1:
            st.caption(tr("old_status"))
            st.markdown(f"### {result.get('old_status', '')}")

        with col2:
            st.caption(tr("new_status"))
            st.markdown(f"### :green[{result.get('new_status', '')}]")

        if result.get("new_status") == "Completed":
            st.success(tr("distribution_done"))

        elif result.get("new_status") == "Cancelled":
            st.warning("Booking cancelled. No ration was recorded as distributed.")

    if result.get("notification_required"):
        if result.get("notification_saved"):
            st.success(f"🔔 {tr('notification_sent')}")
        else:
            st.warning(tr("notification_error"))

    st.caption(
        f"{tr('booking_id')}: {result.get('booking_id', '')}"
    )

    if st.button(
        f"📋 {tr('back_queue')}",
        use_container_width=True
    ):
        st.session_state["queue_page"] = "main"
        st.session_state.pop("queue_selected_booking", None)
        st.session_state.pop("queue_update_result", None)
        st.rerun()


# =========================================================
# QUEUE CARD
# =========================================================

def show_beneficiary_queue_card(booking, view_name):
    document_id = booking.get("document_id")

    if not document_id:
        return

    token = booking.get("token", "Not available")
    status = normalize_status(booking.get("status", "Booked"))

    with st.container(border=True):
        st.markdown(f"## 🎫 {token}")
        st.subheader(f"👤 {booking.get('name', 'Unknown Beneficiary')}")

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"**{tr('bpl')}:** {booking.get('bpl_number', '')}")
            st.write(f"**{tr('category')}:** {booking.get('category', '')}")
            st.write(f"**{tr('session')}:** {booking.get('session', '')}")

        with col2:
            st.write(f"**{tr('distribution_date')}:** {format_date(booking.get('distribution_date'))}")
            st.write(f"**{tr('time_slot')}:** {booking.get('time_slot_display', '')}")
            st.write(f"**{tr('shop_id')}:** {booking.get('shop_id', '')}")

        st.divider()

        if status == "Serving":
            st.success(f"🟢 {tr('serving_now')}")
        elif status == "Waiting":
            st.warning("🟡 Waiting")
        elif status == "Missed":
            st.error("Missed")
        else:
            st.info(f"Status: {status}")

        if st.button(
            f"➡️ {tr('next')}",
            key=f"next_{document_id}_{view_name}",
            use_container_width=True,
            type="primary"
        ):
            st.session_state["queue_selected_booking"] = booking.copy()
            st.session_state["queue_page"] = "details"
            st.rerun()


def show_queue_list(bookings, view_name):
    if not bookings:
        st.info(tr("empty"))
        return

    for booking in bookings:
        show_beneficiary_queue_card(booking, view_name)
        st.write("")


# =========================================================
# QUEUE SUMMARY
# =========================================================

def show_queue_summary(bookings):
    counts = {
        "Booked": 0,
        "Waiting": 0,
        "Serving": 0,
        "Completed": 0,
        "Missed": 0,
        "Cancelled": 0
    }

    for booking in bookings:
        status = normalize_status(booking.get("status", "Booked"))

        if status in counts:
            counts[status] += 1

    st.divider()
    st.subheader(f"📊 {tr('summary')}")

    summary = [
        (tr("total"), len(bookings)),
        (tr("booked"), counts["Booked"]),
        (tr("waiting"), counts["Waiting"]),
        (tr("serving"), counts["Serving"]),
        (tr("completed"), counts["Completed"]),
        (tr("missed"), counts["Missed"]),
        (tr("cancelled"), counts["Cancelled"])
    ]

    columns = st.columns(7)

    for column, (label, value) in zip(columns, summary):
        with column:
            st.metric(label=label, value=value)


# =========================================================
# MAIN QUEUE MANAGEMENT
# =========================================================

def show_queue_management():
    db = initialize_firebase()

    if db is None:
        st.error("Unable to connect to Firebase.")
        return

    current_page = st.session_state.get("queue_page", "main")

    if current_page == "details":
        show_beneficiary_details_page(db)
        return

    if current_page == "updated":
        show_status_updated_page()
        return

    st.title(f"👥 {tr('title')}")
    st.write(tr("description"))

    owner = st.session_state.get("owner", {})

    if not isinstance(owner, dict):
        owner = {}

    owner_role = str(
        st.session_state.get(
            "owner_role",
            owner.get("role", "owner")
        )
    ).lower()

    shop_id = (
        st.session_state.get("owner_shop_id")
        or owner.get("shop_id")
        or "SHOP001"
    )

    is_admin = owner_role == "admin"

    # Distribution report
    show_excel_report(db, shop_id, is_admin)

    st.divider()

    bookings = load_bookings(db)
    beneficiary_lookup = load_beneficiary_lookup(db)
    schedule_lookup = load_schedule_lookup(db)

    enriched_bookings = []

    for booking in bookings:
        enriched_bookings.append(
            enrich_booking(
                booking,
                beneficiary_lookup,
                schedule_lookup
            )
        )

    if not is_admin:
        enriched_bookings = [
            booking
            for booking in enriched_bookings
            if str(booking.get("shop_id", "")) == str(shop_id)
        ]

    # Hide Completed and Cancelled from active queue.
    active_bookings = [
        booking
        for booking in enriched_bookings
        if normalize_status(booking.get("status"))
        not in ["Completed", "Cancelled"]
    ]

    active_bookings = sort_bookings(active_bookings)

    morning_tab, afternoon_tab, all_tab = st.tabs([
        f"🌅 {tr('morning')}",
        f"🌇 {tr('afternoon')}",
        f"📋 {tr('all')}"
    ])

    with morning_tab:
        st.subheader(f"🌅 {tr('morning')}")

        morning_bookings = [
            booking for booking in active_bookings
            if booking.get("session") == "Morning"
        ]

        show_queue_list(morning_bookings, "morning")

    with afternoon_tab:
        st.subheader(f"🌇 {tr('afternoon')}")

        afternoon_bookings = [
            booking for booking in active_bookings
            if booking.get("session") == "Afternoon"
        ]

        show_queue_list(afternoon_bookings, "afternoon")

    with all_tab:
        st.subheader(f"📋 {tr('all')}")
        show_queue_list(active_bookings, "all")

    show_queue_summary(active_bookings)