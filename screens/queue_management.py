
import streamlit as st
from datetime import datetime, date, time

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

BOOKING_STATUSES = [
    "Booked",
    "Waiting",
    "Serving",
    "Completed",
    "Missed",
    "Cancelled"
]

NOTIFY_STATUSES = [
    "Waiting",
    "Serving",
    "Completed"
]

SESSION_ORDER = {
    "Morning": 1,
    "Afternoon": 2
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
        "no_selection": "Please select a beneficiary from the queue."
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
        "no_selection": "ಸರದಿಯಿಂದ ಫಲಾನುಭವಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ."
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
        "no_selection": "कृपया कतार से लाभार्थी चुनें।"
    }
}


# =========================================================
# LANGUAGE
# =========================================================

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

    return TEXT.get(language, TEXT["en"]).get(
        key,
        TEXT["en"].get(key, key)
    )


# =========================================================
# GENERAL HELPERS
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

        for fmt in [
            "%Y-%m-%d",
            "%d-%m-%Y",
            "%d/%m/%Y",
            "%Y/%m/%d"
        ]:

            try:
                return datetime.strptime(
                    value.strip(), fmt
                ).date()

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

        for fmt in [
            "%I:%M %p",
            "%H:%M",
            "%H:%M:%S",
            "%I:%M:%S %p"
        ]:

            try:
                return datetime.strptime(
                    value.strip(), fmt
                ).strftime("%I:%M %p")

            except ValueError:
                continue

    return str(value or "Not available")


def get_time_slot(booking, schedule=None):

    schedule = schedule or {}

    start = first_value(
        booking,
        ["start_time", "slot_start", "from_time"],
        first_value(
            schedule,
            ["start_time", "start", "from_time"],
            ""
        )
    )

    end = first_value(
        booking,
        ["end_time", "slot_end", "to_time"],
        first_value(
            schedule,
            ["end_time", "end", "to_time"],
            ""
        )
    )

    if start and end:
        return f"{parse_time(start)} - {parse_time(end)}"

    return str(
        first_value(
            booking,
            ["time_slot", "slot", "time"],
            first_value(schedule, ["time_slot"], "Not available")
        )
    )


# =========================================================
# FIRESTORE DATA
# =========================================================

def load_beneficiary_lookup(db):

    lookup = {}

    try:

        docs = db.collection(
            BENEFICIARY_COLLECTION
        ).stream()

        for doc in docs:

            data = doc.to_dict() or {}

            data["document_id"] = doc.id

            bpl = str(
                first_value(
                    data,
                    ["bpl_number", "bpl", "bpl_no"],
                    ""
                )
            ).strip()

            if bpl:
                lookup[bpl] = data

            lookup[doc.id] = data

    except Exception as e:

        st.warning(
            f"Could not load beneficiary details: {e}"
        )

    return lookup


def load_schedule_lookup(db):

    lookup = {}

    try:

        docs = db.collection(
            SCHEDULE_COLLECTION
        ).stream()

        for doc in docs:

            data = doc.to_dict() or {}

            data["document_id"] = doc.id

            lookup[doc.id] = data

            schedule_id = first_value(
                data,
                ["schedule_id", "id"],
                ""
            )

            if schedule_id:
                lookup[str(schedule_id)] = data

    except Exception as e:

        st.warning(
            f"Could not load schedule details: {e}"
        )

    return lookup


def load_bookings(db):

    bookings = []

    try:

        docs = db.collection(
            BOOKING_COLLECTION
        ).stream()

        for doc in docs:

            data = doc.to_dict() or {}

            data["document_id"] = doc.id

            data["status"] = normalize_status(
                data.get("status", "Booked")
            )

            bookings.append(data)

    except Exception as e:

        st.error(f"Unable to load bookings: {e}")

    return bookings


# =========================================================
# ENRICH BOOKING DETAILS
# =========================================================

def enrich_booking(
    booking,
    beneficiary_lookup,
    schedule_lookup
):

    item = booking.copy()

    bpl = str(
        first_value(
            item,
            ["bpl_number", "bpl", "bpl_no"],
            ""
        )
    ).strip()

    beneficiary_id = str(
        first_value(
            item,
            ["beneficiary_id", "user_id"],
            ""
        )
    )

    beneficiary = beneficiary_lookup.get(bpl, {})

    if not beneficiary and beneficiary_id:
        beneficiary = beneficiary_lookup.get(
            beneficiary_id, {}
        )

    schedule_id = str(
        first_value(
            item,
            ["schedule_id", "distribution_schedule_id"],
            ""
        )
    )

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
        beneficiary_id
        or beneficiary.get("document_id", "")
    )

    item["bpl_number"] = bpl or first_value(
        beneficiary,
        ["bpl_number", "bpl", "bpl_no"],
        "Not available"
    )

    item["category"] = normalize_category(
        first_value(
            item,
            ["category", "beneficiary_category", "priority"],
            first_value(
                beneficiary,
                ["category", "beneficiary_category"],
                "General"
            )
        )
    )

    item["token"] = first_value(
        item,
        ["token", "token_number", "ticket_number"],
        "Not available"
    )

    item["session"] = normalize_session(
        first_value(
            item,
            ["session", "distribution_session"],
            first_value(
                schedule,
                ["session", "distribution_session"],
                "Morning"
            )
        )
    )

    item["distribution_date"] = first_value(
        item,
        [
            "distribution_date",
            "schedule_date",
            "booking_date",
            "date"
        ],
        first_value(
            schedule,
            ["distribution_date", "schedule_date", "date"],
            None
        )
    )

    item["distribution_day"] = first_value(
        item,
        ["distribution_day", "day"],
        first_value(
            schedule,
            ["distribution_day", "day"],
            "Not available"
        )
    )

    item["time_slot_display"] = get_time_slot(
        item, schedule
    )

    item["shop_id"] = first_value(
        item,
        ["shop_id", "fair_price_shop_id"],
        first_value(
            beneficiary,
            ["shop_id"],
            "SHOP001"
        )
    )

    item["status"] = normalize_status(
        item.get("status", "Booked")
    )

    return item


def sort_bookings(bookings):

    def sort_key(item):

        distribution_date = parse_date(
            item.get("distribution_date")
        )

        return (
            distribution_date or date.max,
            SESSION_ORDER.get(item.get("session"), 3),
            str(item.get("token", ""))
        )

    return sorted(bookings, key=sort_key)


# =========================================================
# MULTILINGUAL QUEUE NOTIFICATIONS
# =========================================================

def get_notification_translations(booking, new_status):

    name = booking.get("name", "Beneficiary")

    token = booking.get("token", "Not available")

    messages = {

        "Waiting": {

            "en": {
                "title": "Token Waiting",
                "message": (
                    f"Hello {name}, your token {token} "
                    "is waiting. Please wait for your turn."
                )
            },

            "kn": {
                "title": "ಟೋಕನ್ ಕಾಯುತ್ತಿದೆ",
                "message": (
                    f"ನಮಸ್ಕಾರ {name}, ನಿಮ್ಮ ಟೋಕನ್ {token} "
                    "ಕಾಯುತ್ತಿದೆ. ದಯವಿಟ್ಟು ನಿಮ್ಮ ಸರದಿಗಾಗಿ ಕಾಯಿರಿ."
                )
            },

            "hi": {
                "title": "टोकन प्रतीक्षा में है",
                "message": (
                    f"नमस्ते {name}, आपका टोकन {token} "
                    "प्रतीक्षा में है। कृपया अपनी बारी का इंतजार करें।"
                )
            }
        },

        "Serving": {

            "en": {
                "title": "Your Turn Has Arrived",
                "message": (
                    f"Hello {name}, your token {token} "
                    "is now being served. Please collect your ration."
                )
            },

            "kn": {
                "title": "ನಿಮ್ಮ ಸರದಿ ಬಂದಿದೆ",
                "message": (
                    f"ನಮಸ್ಕಾರ {name}, ನಿಮ್ಮ ಟೋಕನ್ {token} "
                    "ಗೆ ಈಗ ಸೇವೆ ನೀಡಲಾಗುತ್ತಿದೆ. ದಯವಿಟ್ಟು ನಿಮ್ಮ ರೇಷನ್ ಪಡೆಯಿರಿ."
                )
            },

            "hi": {
                "title": "आपकी बारी आ गई है",
                "message": (
                    f"नमस्ते {name}, आपके टोकन {token} "
                    "की सेवा शुरू हो गई है। कृपया अपना राशन प्राप्त करें।"
                )
            }
        },

        "Completed": {

            "en": {
                "title": "Ration Collection Completed",
                "message": (
                    f"Hello {name}, your ration collection "
                    f"for token {token} has been completed successfully."
                )
            },

            "kn": {
                "title": "ರೇಷನ್ ವಿತರಣೆ ಪೂರ್ಣಗೊಂಡಿದೆ",
                "message": (
                    f"ನಮಸ್ಕಾರ {name}, ನಿಮ್ಮ ಟೋಕನ್ {token} "
                    "ರೇಷನ್ ವಿತರಣೆ ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿದೆ."
                )
            },

            "hi": {
                "title": "राशन वितरण पूरा हुआ",
                "message": (
                    f"नमस्ते {name}, आपके टोकन {token} "
                    "का राशन वितरण सफलतापूर्वक पूरा हो गया है।"
                )
            }
        }
    }

    return messages.get(new_status, {})


# =========================================================
# SAVE BENEFICIARY NOTIFICATION
# =========================================================

def save_status_notification(
    db,
    booking,
    old_status,
    new_status
):

    if new_status not in NOTIFY_STATUSES:
        return

    translations = get_notification_translations(
        booking,
        new_status
    )

    if not translations:
        return

    english = translations["en"]

    beneficiary_id = str(
        booking.get("beneficiary_id", "")
    )

    bpl_number = str(
        booking.get("bpl_number", "")
    )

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

        "shop_id": str(
            booking.get("shop_id", "SHOP001")
        ),

        "booking_id": booking.get("document_id", ""),

        "token": str(
            booking.get("token", "Not available")
        ),

        "old_status": old_status,

        "status": new_status,

        "is_read": False,

        "read": False,

        "created_at": datetime.now()
    }

    db.collection(
        NOTIFICATION_COLLECTION
    ).add(notification_data)


# =========================================================
# UPDATE BOOKING STATUS
# =========================================================

def update_booking_status(db, booking, new_status):

    document_id = booking.get("document_id")

    if not document_id:
        raise ValueError(
            "Booking document ID is missing."
        )

    old_status = normalize_status(
        booking.get("status", "Booked")
    )

    new_status = normalize_status(new_status)

    if old_status == new_status:
        return False

    # Update booking in Firestore
    db.collection(
        BOOKING_COLLECTION
    ).document(document_id).update({

        "status": new_status,

        "updated_at": datetime.now()

    })

    notification_saved = True

    notification_error = ""

    # Notify only for Waiting, Serving and Completed
    if new_status in NOTIFY_STATUSES:

        try:

            save_status_notification(
                db,
                booking,
                old_status,
                new_status
            )

        except Exception as e:

            notification_saved = False

            notification_error = str(e)

    st.session_state["queue_update_result"] = {

        "name": booking.get(
            "name",
            "Unknown Beneficiary"
        ),

        "token": booking.get(
            "token",
            "Not available"
        ),

        "bpl_number": booking.get(
            "bpl_number",
            "Not available"
        ),

        "category": booking.get(
            "category",
            "General"
        ),

        "session": booking.get(
            "session",
            "Morning"
        ),

        "time_slot": booking.get(
            "time_slot_display",
            "Not available"
        ),

        "shop_id": booking.get(
            "shop_id",
            "SHOP001"
        ),

        "old_status": old_status,

        "new_status": new_status,

        "booking_id": document_id,

        "notification_saved": notification_saved,

        "notification_required": (
            new_status in NOTIFY_STATUSES
        ),

        "notification_error": notification_error
    }

    st.session_state["queue_page"] = "updated"

    return True


# =========================================================
# BENEFICIARY DETAILS PAGE
# =========================================================

def show_beneficiary_details_page(db):

    booking = st.session_state.get(
        "queue_selected_booking"
    )

    if not booking:

        st.warning(tr("no_selection"))

        if st.button(
            tr("back_queue"),
            use_container_width=True
        ):

            st.session_state["queue_page"] = "main"

            st.rerun()

        return

    st.title(f"🎫 {tr('details')}")

    st.markdown(
        f"## Token: {booking.get('token', 'Not available')}"
    )

    with st.container(border=True):

        st.subheader(
            f"👤 {booking.get('name', 'Unknown Beneficiary')}"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                f"**{tr('bpl')}:** "
                f"{booking.get('bpl_number', 'Not available')}"
            )

            st.write(
                f"**{tr('category')}:** "
                f"{booking.get('category', 'General')}"
            )

            st.write(
                f"**{tr('shop_id')}:** "
                f"{booking.get('shop_id', 'SHOP001')}"
            )

        with col2:

            st.write(
                f"**{tr('distribution_date')}:** "
                f"{format_date(booking.get('distribution_date'))}"
            )

            st.write(
                f"**{tr('distribution_day')}:** "
                f"{booking.get('distribution_day', 'Not available')}"
            )

            st.write(
                f"**{tr('session')}:** "
                f"{booking.get('session', 'Morning')}"
            )

        st.write(
            f"**{tr('time_slot')}:** "
            f"{booking.get('time_slot_display', 'Not available')}"
        )

        st.write(
            f"**{tr('booking_id')}:** "
            f"{booking.get('document_id', '')}"
        )

        st.divider()

        current_status = normalize_status(
            booking.get("status", "Booked")
        )

        st.write(
            f"**{tr('current_status')}:** {current_status}"
        )

        selected_status = st.selectbox(
            tr("select_status"),
            BOOKING_STATUSES,
            index=BOOKING_STATUSES.index(current_status),
            key=f"detail_status_{booking.get('document_id')}"
        )

        if selected_status == "Serving":

            st.info(
                f"🟢 {booking.get('name')} - "
                f"{tr('serving_now')}"
            )

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                f"⬅️ {tr('back_queue')}",
                use_container_width=True
            ):

                st.session_state["queue_page"] = "main"

                st.session_state.pop(
                    "queue_selected_booking",
                    None
                )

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

                    st.error(
                        f"{tr('error')}: {e}"
                    )


# =========================================================
# UPDATED STATUS CONFIRMATION PAGE
# =========================================================

def show_status_updated_page():

    result = st.session_state.get(
        "queue_update_result",
        {}
    )

    st.title(f"✅ {tr('updated_title')}")

    if not result:

        st.info("No recent status update found.")

        if st.button(
            tr("back_queue"),
            use_container_width=True
        ):

            st.session_state["queue_page"] = "main"

            st.rerun()

        return

    st.success(tr("success"))

    with st.container(border=True):

        st.markdown(
            f"## 🎫 {result.get('token', 'Not available')}"
        )

        st.subheader(
            f"👤 {result.get('name', 'Unknown Beneficiary')}"
        )

        st.write(
            f"**{tr('bpl')}:** "
            f"{result.get('bpl_number', 'Not available')}"
        )

        st.write(
            f"**{tr('category')}:** "
            f"{result.get('category', 'General')}"
        )

        st.write(
            f"**{tr('session')}:** "
            f"{result.get('session', 'Morning')}"
        )

        st.write(
            f"**{tr('time_slot')}:** "
            f"{result.get('time_slot', 'Not available')}"
        )

        st.write(
            f"**{tr('shop_id')}:** "
            f"{result.get('shop_id', 'SHOP001')}"
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.caption(tr("old_status"))

            st.markdown(
                f"### {result.get('old_status', '')}"
            )

        with col2:

            st.caption(tr("new_status"))

            st.markdown(
                f"### :green[{result.get('new_status', '')}]"
            )

        if result.get("new_status") == "Serving":

            st.success(
                f"🟢 {result.get('name')} - "
                f"{tr('serving_now')}"
            )

        elif result.get("new_status") == "Completed":

            st.success(
                f"✅ {result.get('name')} - "
                f"{tr('distribution_done')}"
            )

    if result.get("notification_required"):

        if result.get("notification_saved"):

            st.success(
                f"🔔 {tr('notification_sent')}"
            )

        else:

            st.warning(
                f"🔔 {tr('notification_error')}"
            )

            if result.get("notification_error"):

                st.caption(
                    result["notification_error"]
                )

    else:

        st.info(
            "No beneficiary notification is required for this status."
        )

    st.caption(
        f"{tr('booking_id')}: "
        f"{result.get('booking_id', '')}"
    )

    st.divider()

    if st.button(
        f"📋 {tr('back_queue')}",
        use_container_width=True
    ):

        st.session_state["queue_page"] = "main"

        st.session_state.pop(
            "queue_selected_booking",
            None
        )

        st.session_state.pop(
            "queue_update_result",
            None
        )

        st.rerun()


# =========================================================
# QUEUE BENEFICIARY CARD
# =========================================================

def show_beneficiary_queue_card(booking, view_name):

    document_id = booking.get("document_id")

    if not document_id:
        return

    token = booking.get(
        "token",
        "Not available"
    )

    status = normalize_status(
        booking.get("status", "Booked")
    )

    with st.container(border=True):

        st.markdown(f"## 🎫 {token}")

        st.subheader(
            f"👤 {booking.get('name', 'Unknown Beneficiary')}"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                f"**{tr('bpl')}:** "
                f"{booking.get('bpl_number', 'Not available')}"
            )

            st.write(
                f"**{tr('category')}:** "
                f"{booking.get('category', 'General')}"
            )

            st.write(
                f"**{tr('session')}:** "
                f"{booking.get('session', 'Morning')}"
            )

        with col2:

            st.write(
                f"**{tr('distribution_date')}:** "
                f"{format_date(booking.get('distribution_date'))}"
            )

            st.write(
                f"**{tr('time_slot')}:** "
                f"{booking.get('time_slot_display', 'Not available')}"
            )

            st.write(
                f"**{tr('shop_id')}:** "
                f"{booking.get('shop_id', 'SHOP001')}"
            )

        st.divider()

        if status == "Serving":

            st.success(
                f"🟢 {tr('serving_now')}"
            )

        elif status == "Completed":

            st.success(
                f"✅ {tr('distribution_done')}"
            )

        elif status == "Waiting":

            st.warning("🟡 Waiting")

        elif status == "Missed":

            st.error("Missed")

        elif status == "Cancelled":

            st.error("Cancelled")

        else:

            st.info(f"Status: {status}")

        if st.button(
            f"➡️ {tr('next')}",
            key=f"next_{document_id}_{view_name}",
            use_container_width=True,
            type="primary"
        ):

            st.session_state[
                "queue_selected_booking"
            ] = booking.copy()

            st.session_state["queue_page"] = "details"

            st.rerun()


# =========================================================
# QUEUE LIST
# =========================================================

def show_queue_list(bookings, view_name):

    if not bookings:

        st.info(tr("empty"))

        return

    for booking in bookings:

        show_beneficiary_queue_card(
            booking,
            view_name
        )

        st.write("")


# =========================================================
# QUEUE SUMMARY - BOTTOM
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

        status = normalize_status(
            booking.get("status", "Booked")
        )

        if status in counts:
            counts[status] += 1

    st.divider()

    st.subheader(
        f"📊 {tr('summary')}"
    )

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

    for column, (label, value) in zip(
        columns,
        summary
    ):

        with column:

            st.metric(
                label=label,
                value=value
            )


# =========================================================
# MAIN QUEUE MANAGEMENT
# =========================================================

def show_queue_management():

    db = initialize_firebase()

    if db is None:

        st.error("Unable to connect to Firebase.")

        return

    # -----------------------------------------------------
    # OPEN SEPARATE PAGES
    # -----------------------------------------------------

    current_page = st.session_state.get(
        "queue_page",
        "main"
    )

    if current_page == "details":

        show_beneficiary_details_page(db)

        return

    if current_page == "updated":

        show_status_updated_page()

        return

    # -----------------------------------------------------
    # HEADER
    # -----------------------------------------------------

    st.title(
        f"👥 {tr('title')}"
    )

    st.write(
        tr("description")
    )

    # -----------------------------------------------------
    # OWNER DETAILS
    # -----------------------------------------------------

    owner = st.session_state.get(
        "owner",
        {}
    )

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

    # -----------------------------------------------------
    # LOAD LATEST FIRESTORE DATA
    # -----------------------------------------------------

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

    # -----------------------------------------------------
    # SHOP FILTER
    # -----------------------------------------------------

    if not is_admin:

        enriched_bookings = [

            booking
            for booking in enriched_bookings

            if str(
                booking.get("shop_id", "")
            ) == str(shop_id)

        ]

    enriched_bookings = sort_bookings(
        enriched_bookings
    )

    # -----------------------------------------------------
    # QUEUE TABS
    # -----------------------------------------------------

    morning_tab, afternoon_tab, all_tab = st.tabs([

        f"🌅 {tr('morning')}",

        f"🌇 {tr('afternoon')}",

        f"📋 {tr('all')}"

    ])

    with morning_tab:

        st.subheader(
            f"🌅 {tr('morning')}"
        )

        morning_bookings = [

            booking
            for booking in enriched_bookings

            if booking.get("session") == "Morning"

        ]

        show_queue_list(
            morning_bookings,
            "morning"
        )

    with afternoon_tab:

        st.subheader(
            f"🌇 {tr('afternoon')}"
        )

        afternoon_bookings = [

            booking
            for booking in enriched_bookings

            if booking.get("session") == "Afternoon"

        ]

        show_queue_list(
            afternoon_bookings,
            "afternoon"
        )

    with all_tab:

        st.subheader(
            f"📋 {tr('all')}"
        )

        show_queue_list(
            enriched_bookings,
            "all"
        )

    # -----------------------------------------------------
    # QUEUE SUMMARY - ALWAYS LAST
    # -----------------------------------------------------

    show_queue_summary(
        enriched_bookings
    )
