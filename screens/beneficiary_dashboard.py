
from pathlib import Path
import sys
import streamlit as st
import secrets
import hashlib
import qrcode
from io import BytesIO
from datetime import datetime, date

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from utils.database import initialize_firebase


# =========================================================
# CONFIGURATION
# =========================================================

SHOP_ID = "SHOP001"

PAID_ITEMS = ["Wheat", "Cooking Oil", "Soap", "Pulses / Dal"]
FREE_ITEMS = ["Rice", "Ragi"]
TOTAL_RATION_AMOUNT = 100

STOCK_COLLECTION = "stock"
STOCK_DOCUMENT = "shop_inventory"
BOOKING_COLLECTION = "bookings"
SCHEDULE_COLLECTION = "schedules"
NOTIFICATION_COLLECTION = "notifications"

STOCK_ITEMS = {
    "Rice": "KG",
    "Ragi": "KG",
    "Wheat": "1 KG Packets",
    "Pulses / Dal": "1 KG Packets",
    "Soap": "Pieces",
    "Cooking Oil": "1 KG Packets"
}

DISPLAY_ORDER = list(STOCK_ITEMS.keys())


# =========================================================
# TRANSLATIONS
# =========================================================

TRANSLATIONS = {
    "en": {
        "dashboard": "Dashboard",
        "live_stock": "Live Stock",
        "book_token": "Book Token",
        "my_ticket": "My Ticket",
        "notifications": "Notifications",
        "profile": "My Profile",
        "logout": "Logout",
        "welcome": "Welcome",
        "published_schedules": "Published Schedules",
        "select_schedule": "Select Schedule",
        "select_slot": "Select Time Slot",
        "free_items": "Free Items",
        "paid_items": "Select Any Two Paid Items",
        "total_amount": "Total Amount",
        "confirm_booking": "Continue to Payment",
        "no_schedule": "No published schedules available.",
        "no_ticket": "No active ticket found.",
        "payment_title": "UPI Payment",
        "pay_now": "Pay ₹100",
        "payment_success": "Payment successful!",
        "transaction_id": "Transaction ID",
        "ticket_details": "Ticket Details",
        "booking_status": "Booking Status",
        "no_notifications": "No notifications available.",
        "name": "Name",
        "bpl_number": "BPL / Ration Card Number",
        "category": "Category",
        "date": "Date",
        "time": "Time",
        "items": "Selected Items",
        "payment_status": "Payment Status",
        "choose_two": "Please select exactly two paid items.",
        "already_booked": "You already have an active booking.",
        "slot_full": "This time slot is not available.",
        "booking_success": "Token booked successfully!",
        "no_items": "Please select your ration items.",
        "payment_required": "Please complete payment first.",
        "morning": "Morning",
        "afternoon": "Afternoon",
        "available": "Available",
        "booked": "Booked",
        "no_stock": "Stock information is not available yet.",
        "stock_available": "Available Quantity",
        "limited_stock": "Limited stock",
        "out_of_stock": "Out of Stock",
        "session_time": "Session Time",
        "slot_duration": "Slot Duration",
        "mark_read": "Mark as Read",
        "read": "Read",
        "unread": "Unread",
        "dashboard_message": "Your ration booking and beneficiary details are available here.",
        "stock_updated": "Stock Updated",
        "stock_low": "Low Stock Alert",
        "stock_empty": "Out of Stock Alert",
        "schedule_published": "Schedule Published",
        "stock_item": "Item",
        "old_quantity": "Previous quantity",
        "new_quantity": "Updated quantity",
        "notification_date": "Notification Date",
        "token_number": "Token Number",
        "scan_pay": "Scan & Pay",
        "payment_summary": "Payment Summary",
        "payment_mode": "Payment Mode",
        "beneficiary": "Beneficiary",
        "scan_instruction": "Scan the QR code to view payment reference.",
        "payment_reference": "Payment Reference"
    },
    "kn": {
        "dashboard": "ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "live_stock": "ಲೈವ್ ಸ್ಟಾಕ್",
        "book_token": "ಟೋಕನ್ ಬುಕ್ ಮಾಡಿ",
        "my_ticket": "ನನ್ನ ಟಿಕೆಟ್",
        "notifications": "ಅಧಿಸೂಚನೆಗಳು",
        "profile": "ನನ್ನ ಪ್ರೊಫೈಲ್",
        "logout": "ಲಾಗ್ ಔಟ್",
        "welcome": "ಸ್ವಾಗತ",
        "published_schedules": "ಪ್ರಕಟಿತ ವೇಳಾಪಟ್ಟಿಗಳು",
        "select_schedule": "ವೇಳಾಪಟ್ಟಿ ಆಯ್ಕೆಮಾಡಿ",
        "select_slot": "ಸಮಯ ಆಯ್ಕೆಮಾಡಿ",
        "free_items": "ಉಚಿತ ವಸ್ತುಗಳು",
        "paid_items": "ಯಾವುದಾದರೂ ಎರಡು ಪಾವತಿ ವಸ್ತುಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "total_amount": "ಒಟ್ಟು ಮೊತ್ತ",
        "confirm_booking": "ಪಾವತಿಗೆ ಮುಂದುವರಿಯಿರಿ",
        "no_schedule": "ಪ್ರಕಟಿತ ವೇಳಾಪಟ್ಟಿ ಲಭ್ಯವಿಲ್ಲ.",
        "no_ticket": "ಸಕ್ರಿಯ ಟಿಕೆಟ್ ಕಂಡುಬಂದಿಲ್ಲ.",
        "payment_title": "UPI ಪಾವತಿ",
        "pay_now": "₹100 ಪಾವತಿಸಿ",
        "payment_success": "ಪಾವತಿ ಯಶಸ್ವಿಯಾಗಿದೆ!",
        "transaction_id": "ವಹಿವಾಟು ಸಂಖ್ಯೆ",
        "ticket_details": "ಟಿಕೆಟ್ ವಿವರಗಳು",
        "booking_status": "ಬುಕಿಂಗ್ ಸ್ಥಿತಿ",
        "no_notifications": "ಅಧಿಸೂಚನೆಗಳಿಲ್ಲ.",
        "name": "ಹೆಸರು",
        "bpl_number": "BPL / ರೇಷನ್ ಕಾರ್ಡ್ ಸಂಖ್ಯೆ",
        "category": "ವರ್ಗ",
        "date": "ದಿನಾಂಕ",
        "time": "ಸಮಯ",
        "items": "ಆಯ್ಕೆ ಮಾಡಿದ ವಸ್ತುಗಳು",
        "payment_status": "ಪಾವತಿ ಸ್ಥಿತಿ",
        "choose_two": "ನಿಖರವಾಗಿ ಎರಡು ಪಾವತಿ ವಸ್ತುಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "already_booked": "ನಿಮಗೆ ಈಗಾಗಲೇ ಸಕ್ರಿಯ ಬುಕಿಂಗ್ ಇದೆ.",
        "slot_full": "ಈ ಸಮಯ ಲಭ್ಯವಿಲ್ಲ.",
        "booking_success": "ಟೋಕನ್ ಯಶಸ್ವಿಯಾಗಿ ಬುಕ್ ಆಗಿದೆ!",
        "no_items": "ದಯವಿಟ್ಟು ಪಡಿತರ ವಸ್ತುಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "payment_required": "ಮೊದಲು ಪಾವತಿಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ.",
        "morning": "ಬೆಳಿಗ್ಗೆ",
        "afternoon": "ಮಧ್ಯಾಹ್ನ",
        "available": "ಲಭ್ಯವಿದೆ",
        "booked": "ಬುಕ್ ಆಗಿದೆ",
        "no_stock": "ಸ್ಟಾಕ್ ಮಾಹಿತಿ ಲಭ್ಯವಿಲ್ಲ.",
        "stock_available": "ಲಭ್ಯವಿರುವ ಪ್ರಮಾಣ",
        "limited_stock": "ಕಡಿಮೆ ಸ್ಟಾಕ್",
        "out_of_stock": "ಸ್ಟಾಕ್ ಖಾಲಿಯಾಗಿದೆ",
        "session_time": "ಅಧಿವೇಶನದ ಸಮಯ",
        "slot_duration": "ಸ್ಲಾಟ್ ಅವಧಿ",
        "mark_read": "ಓದಲಾಗಿದೆ ಎಂದು ಗುರುತಿಸಿ",
        "read": "ಓದಲಾಗಿದೆ",
        "unread": "ಓದಿಲ್ಲ",
        "dashboard_message": "ನಿಮ್ಮ ಪಡಿತರ ಬುಕಿಂಗ್ ಮತ್ತು ಫಲಾನುಭವಿಗಳ ವಿವರಗಳು ಇಲ್ಲಿ ಲಭ್ಯವಿವೆ.",
        "stock_updated": "ಸ್ಟಾಕ್ ನವೀಕರಿಸಲಾಗಿದೆ",
        "stock_low": "ಕಡಿಮೆ ಸ್ಟಾಕ್ ಎಚ್ಚರಿಕೆ",
        "stock_empty": "ಸ್ಟಾಕ್ ಖಾಲಿಯಾಗಿದೆ",
        "schedule_published": "ವೇಳಾಪಟ್ಟಿ ಪ್ರಕಟಿಸಲಾಗಿದೆ",
        "stock_item": "ವಸ್ತು",
        "old_quantity": "ಹಿಂದಿನ ಪ್ರಮಾಣ",
        "new_quantity": "ನವೀಕರಿಸಿದ ಪ್ರಮಾಣ",
        "notification_date": "ಅಧಿಸೂಚನೆ ದಿನಾಂಕ",
        "token_number": "ಟೋಕನ್ ಸಂಖ್ಯೆ",
        "scan_pay": "ಸ್ಕ್ಯಾನ್ ಮಾಡಿ ಪಾವತಿಸಿ",
        "payment_summary": "ಪಾವತಿ ವಿವರಗಳು",
        "payment_mode": "ಪಾವತಿ ವಿಧಾನ",
        "beneficiary": "ಫಲಾನುಭವಿ",
        "scan_instruction": "ಪಾವತಿ ಉಲ್ಲೇಖವನ್ನು ನೋಡಲು QR ಕೋಡ್ ಸ್ಕ್ಯಾನ್ ಮಾಡಿ.",
        "payment_reference": "ಪಾವತಿ ಉಲ್ಲೇಖ"
    },
    "hi": {
        "dashboard": "डैशबोर्ड",
        "live_stock": "लाइव स्टॉक",
        "book_token": "टोकन बुक करें",
        "my_ticket": "मेरा टिकट",
        "notifications": "सूचनाएं",
        "profile": "मेरी प्रोफाइल",
        "logout": "लॉग आउट",
        "welcome": "स्वागत है",
        "published_schedules": "प्रकाशित शेड्यूल",
        "select_schedule": "शेड्यूल चुनें",
        "select_slot": "समय चुनें",
        "free_items": "मुफ्त सामग्री",
        "paid_items": "कोई भी दो भुगतान वाली सामग्री चुनें",
        "total_amount": "कुल राशि",
        "confirm_booking": "भुगतान जारी रखें",
        "no_schedule": "कोई प्रकाशित शेड्यूल उपलब्ध नहीं है।",
        "no_ticket": "कोई सक्रिय टिकट नहीं मिला।",
        "payment_title": "UPI भुगतान",
        "pay_now": "₹100 भुगतान करें",
        "payment_success": "भुगतान सफल!",
        "transaction_id": "ट्रांजैक्शन ID",
        "ticket_details": "टिकट विवरण",
        "booking_status": "बुकिंग स्थिति",
        "no_notifications": "कोई सूचना उपलब्ध नहीं है।",
        "name": "नाम",
        "bpl_number": "BPL / राशन कार्ड नंबर",
        "category": "श्रेणी",
        "date": "तारीख",
        "time": "समय",
        "items": "चुनी गई सामग्री",
        "payment_status": "भुगतान स्थिति",
        "choose_two": "कृपया ठीक दो भुगतान वाली सामग्री चुनें।",
        "already_booked": "आपके पास पहले से सक्रिय बुकिंग है।",
        "slot_full": "यह समय उपलब्ध नहीं है।",
        "booking_success": "टोकन सफलतापूर्वक बुक हुआ।",
        "no_items": "कृपया राशन सामग्री चुनें।",
        "payment_required": "पहले भुगतान पूरा करें।",
        "morning": "सुबह",
        "afternoon": "दोपहर",
        "available": "उपलब्ध",
        "booked": "बुक हो गया",
        "no_stock": "स्टॉक जानकारी उपलब्ध नहीं है।",
        "stock_available": "उपलब्ध मात्रा",
        "limited_stock": "कम स्टॉक",
        "out_of_stock": "स्टॉक खत्म",
        "session_time": "सत्र का समय",
        "slot_duration": "स्लॉट अवधि",
        "mark_read": "पढ़ा हुआ चिह्नित करें",
        "read": "पढ़ा गया",
        "unread": "नहीं पढ़ा गया",
        "dashboard_message": "आपकी राशन बुकिंग और लाभार्थी विवरण यहां उपलब्ध हैं।",
        "stock_updated": "स्टॉक अपडेट किया गया",
        "stock_low": "कम स्टॉक चेतावनी",
        "stock_empty": "स्टॉक खत्म",
        "schedule_published": "शेड्यूल प्रकाशित",
        "stock_item": "वस्तु",
        "old_quantity": "पिछली मात्रा",
        "new_quantity": "अपडेट की गई मात्रा",
        "notification_date": "सूचना की तारीख",
        "token_number": "टोकन नंबर",
        "scan_pay": "स्कैन करें और भुगतान करें",
        "payment_summary": "भुगतान विवरण",
        "payment_mode": "भुगतान का तरीका",
        "beneficiary": "लाभार्थी",
        "scan_instruction": "भुगतान संदर्भ देखने के लिए QR कोड स्कैन करें।",
        "payment_reference": "भुगतान संदर्भ"
    }
}


# =========================================================
# LANGUAGE HELPERS
# =========================================================

def get_language():
    language = st.session_state.get("language", "en")
    return language if language in TRANSLATIONS else "en"


def t(key):
    return TRANSLATIONS[get_language()].get(
        key, TRANSLATIONS["en"].get(key, key)
    )


# =========================================================
# BENEFICIARY DETAILS
# =========================================================

def get_beneficiary_details():
    beneficiary = st.session_state.get("beneficiary")

    if not beneficiary:
        beneficiary = st.session_state.get("beneficiary_details", {})

    return beneficiary or {}


def get_beneficiary_id(beneficiary):
    return str(
        beneficiary.get("bpl_number")
        or beneficiary.get("ration_card_number")
        or beneficiary.get("beneficiary_id")
        or beneficiary.get("id")
        or ""
    ).strip()


def get_beneficiary_identifiers(beneficiary):
    possible_fields = [
        "bpl_number", "ration_card_number", "beneficiary_id",
        "id", "user_id", "uid", "document_id",
        "beneficiary_doc_id", "beneficiary_document_id"
    ]

    identifiers = set()

    for field in possible_fields:
        value = beneficiary.get(field)
        if value is not None and str(value).strip():
            identifiers.add(str(value).strip())

    for field in (
        "beneficiary_doc_id",
        "beneficiary_document_id",
        "document_id"
    ):
        value = st.session_state.get(field)
        if value is not None and str(value).strip():
            identifiers.add(str(value).strip())

    primary_id = get_beneficiary_id(beneficiary)
    if primary_id:
        identifiers.add(primary_id)

    return identifiers


def normalize_category(value):
    value = str(value or "General").strip().lower()

    if value in ("senior", "senior citizen", "elderly"):
        return "senior citizen"

    if value in (
        "disability", "disabled", "handicapped",
        "person with disability"
    ):
        return "person with disability"

    return value


# =========================================================
# FIREBASE
# =========================================================

def get_database():
    return initialize_firebase()


# =========================================================
# DATE HELPERS
# =========================================================

def parse_schedule_date(value):
    if isinstance(value, datetime):
        return value.date()

    if isinstance(value, date):
        return value

    if hasattr(value, "to_datetime"):
        return value.to_datetime().date()

    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"):
            try:
                return datetime.strptime(value, fmt).date()
            except ValueError:
                continue

    return None


def format_schedule_date(value):
    parsed = parse_schedule_date(value)
    if parsed:
        return parsed.strftime("%d %B %Y")
    return str(value or "Date not specified")


# =========================================================
# SCHEDULE CATEGORY ELIGIBILITY
# =========================================================

def is_schedule_eligible(schedule, beneficiary):
    beneficiary_category = normalize_category(
        beneficiary.get("category", "General")
    )

    schedule_category = normalize_category(
        schedule.get("category", "General")
    )

    eligible_categories = schedule.get("eligible_categories", [])

    if isinstance(eligible_categories, str):
        eligible_categories = [eligible_categories]

    eligible_categories = [
        normalize_category(item) for item in eligible_categories
    ]

    if schedule_category == "general":
        return beneficiary_category == "general"

    if schedule_category == "special":
        return beneficiary_category in (
            "senior citizen", "person with disability"
        )

    if eligible_categories:
        return (
            beneficiary_category in eligible_categories
            or "all" in eligible_categories
        )

    return schedule_category in ("all", beneficiary_category)


# =========================================================
# LOAD PUBLISHED SCHEDULES
# =========================================================

def get_eligible_schedules(db, beneficiary):
    schedules = []
    docs = db.collection(SCHEDULE_COLLECTION).stream()

    for doc in docs:
        data = doc.to_dict() or {}

        if str(data.get("status", "")).strip().lower() != "published":
            continue

        if not is_schedule_eligible(data, beneficiary):
            continue

        schedule_date = parse_schedule_date(data.get("date"))

        if schedule_date and schedule_date < date.today():
            continue

        data["id"] = doc.id
        schedules.append(data)

    schedules.sort(
        key=lambda item: (
            str(item.get("date", "")),
            0 if item.get("session") == "Morning" else 1
        )
    )

    return schedules


# =========================================================
# SLOT HELPERS
# =========================================================

def get_schedule_slots(schedule):
    slots = schedule.get("slots", [])

    if isinstance(slots, dict):
        slots = list(slots.values())

    if not isinstance(slots, list):
        return []

    return slots


def get_slot_label(slot):
    if isinstance(slot, dict):
        return str(
            slot.get("label")
            or (
                str(slot.get("start", ""))
                + " - "
                + str(slot.get("end", ""))
            )
        ).strip()

    return str(slot).strip()


def get_slot_status(slot):
    if isinstance(slot, dict):
        return str(slot.get("status", "Available"))
    return "Available"


def get_booked_slot_labels(db, schedule_id):
    booked = set()

    docs = (
        db.collection(BOOKING_COLLECTION)
        .where("schedule_id", "==", schedule_id)
        .stream()
    )

    for doc in docs:
        data = doc.to_dict() or {}
        status = str(data.get("status", "")).lower()

        if status not in ("cancelled", "missed"):
            booked.add(str(data.get("slot_time", "")))

    return booked


def get_slot_display_status(slot, booked_slots):
    label = get_slot_label(slot)

    if label in booked_slots:
        return "Booked"

    return get_slot_status(slot)


def get_available_slot_labels(db, schedule):
    booked_slots = get_booked_slot_labels(db, schedule["id"])
    available = []

    for slot in get_schedule_slots(schedule):
        label = get_slot_label(slot)
        status = get_slot_display_status(slot, booked_slots).lower()

        if label and status == "available":
            available.append(label)

    return available


# =========================================================
# LOAD BENEFICIARY BOOKINGS
# =========================================================

def get_my_bookings(db, beneficiary):
    beneficiary_id = get_beneficiary_id(beneficiary)
    identifiers = get_beneficiary_identifiers(beneficiary)
    bookings = []

    docs = db.collection(BOOKING_COLLECTION).stream()

    for doc in docs:
        data = doc.to_dict() or {}
        stored_identifiers = set()

        for field in (
            "bpl_number", "ration_card_number", "beneficiary_id",
            "user_id", "beneficiary_doc_id",
            "beneficiary_document_id"
        ):
            value = data.get(field)

            if value is not None and str(value).strip():
                stored_identifiers.add(str(value).strip())

        if (
            stored_identifiers.intersection(identifiers)
            or (
                beneficiary_id
                and str(data.get("beneficiary_id", "")).strip()
                == beneficiary_id
            )
        ):
            data["id"] = doc.id
            bookings.append(data)

    bookings.sort(
        key=lambda item: str(item.get("created_at", "")),
        reverse=True
    )

    return bookings


def has_active_booking(bookings):
    active_statuses = ["Booked", "Waiting", "Serving"]
    return any(
        booking.get("status") in active_statuses
        for booking in bookings
    )


# =========================================================
# TRANSACTION ID AND TOKEN NUMBER
# =========================================================

def generate_transaction_id():
    return (
        "UPI"
        + datetime.now().strftime("%Y%m%d%H%M%S")
        + secrets.token_hex(2).upper()
    )


def generate_token_number(db, schedule_id):
    docs = (
        db.collection(BOOKING_COLLECTION)
        .where("schedule_id", "==", schedule_id)
        .stream()
    )

    used_numbers = set()

    for doc in docs:
        data = doc.to_dict() or {}
        token_number = str(data.get("token_number", "")).strip()

        if token_number.startswith("TKN"):
            try:
                used_numbers.add(int(token_number[3:]))
            except ValueError:
                continue

    next_number = 1
    while next_number in used_numbers:
        next_number += 1

    return f"TKN{next_number:03d}"


# =========================================================
# CREATE BOOKING
# =========================================================

def create_booking(
    db,
    beneficiary_details,
    schedule,
    slot_time,
    selected_items,
    bookings,
    transaction_id
):
    selected_items = list(dict.fromkeys(
        FREE_ITEMS + [
            item for item in selected_items if item in PAID_ITEMS
        ]
    ))

    paid_selected = [
        item for item in selected_items if item in PAID_ITEMS
    ]

    if len(paid_selected) != 2:
        return False, t("choose_two"), None

    if has_active_booking(bookings):
        return False, t("already_booked"), None

    schedule_date = parse_schedule_date(schedule.get("date"))

    if not schedule_date:
        return False, "Invalid schedule date.", None

    if schedule_date < date.today():
        return False, "This schedule date has passed.", None

    beneficiary_id = get_beneficiary_id(beneficiary_details)

    if not beneficiary_id:
        return False, "Beneficiary ID missing.", None

    available_slots = get_available_slot_labels(db, schedule)

    if slot_time not in available_slots:
        return False, t("slot_full"), None

    booking_key = (
        f"{SHOP_ID}|{schedule['id']}|{slot_time}|{beneficiary_id}"
    )

    booking_id = hashlib.sha256(
        booking_key.encode()
    ).hexdigest()

    booking_ref = (
        db.collection(BOOKING_COLLECTION).document(booking_id)
    )

    if booking_ref.get().exists:
        return False, t("slot_full"), None

    token_number = generate_token_number(db, schedule["id"])

    booking_data = {
        "shop_id": SHOP_ID,
        "beneficiary_id": beneficiary_id,
        "bpl_number": beneficiary_id,
        "ration_card_number": beneficiary_details.get(
            "ration_card_number", beneficiary_id
        ),
        "beneficiary_name": beneficiary_details.get(
            "name", "Beneficiary"
        ),
        "category": beneficiary_details.get("category", "General"),
        "family_members": beneficiary_details.get("family_members", 1),
        "schedule_id": schedule["id"],
        "schedule_date": schedule_date.strftime("%Y-%m-%d"),
        "date": schedule_date.strftime("%Y-%m-%d"),
        "slot_time": str(slot_time),
        "token_number": token_number,
        "selected_items": selected_items,
        "paid_items": paid_selected,
        "free_items": FREE_ITEMS.copy(),
        "total_amount": TOTAL_RATION_AMOUNT,
        "status": "Booked",
        "payment_status": "Paid",
        "payment_mode": "UPI",
        "payment_amount": TOTAL_RATION_AMOUNT,
        "transaction_id": transaction_id,
        "payment_timestamp": datetime.now(),
        "created_at": datetime.now()
    }

    booking_ref.set(booking_data)

    return True, t("booking_success"), booking_data


# =========================================================
# QR CODE GENERATOR
# =========================================================

def generate_payment_qr(transaction_reference):
    qr_data = (
        "SMART-RATION-PAYMENT\n"
        f"Amount: INR {TOTAL_RATION_AMOUNT}\n"
        f"Reference: {transaction_reference}"
    )

    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4
    )

    qr.add_data(qr_data)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")

    image_bytes = BytesIO()
    image.save(image_bytes, format="PNG")
    image_bytes.seek(0)

    return image_bytes


# =========================================================
# DESIGN
# =========================================================

def apply_beneficiary_design():
    st.markdown(
        """
        <style>
        [data-testid="stSidebar"] {display: none;}
        .stApp {background: #f5f8f6;}
        .block-container {
            max-width: 1250px;
            padding-top: 1.5rem;
            padding-bottom: 2rem;
        }
        .main-header {
            background: linear-gradient(120deg, #064e3b, #15803d);
            padding: 26px 30px;
            border-radius: 16px;
            margin-bottom: 20px;
            color: white;
        }
        .main-header h1 {
            color: white;
            margin: 0;
            font-size: 30px;
            font-weight: 700;
        }
        .main-header p {
            color: #dcfce7;
            margin: 5px 0 0 0;
            font-size: 15px;
        }
        .section-heading {
            color: #14532d;
            font-size: 22px;
            font-weight: 700;
            margin-top: 12px;
            margin-bottom: 12px;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: white;
            border: 1px solid #dce9df;
            border-radius: 12px;
        }
        div.stButton > button {
            border-radius: 9px;
            min-height: 42px;
            font-weight: 600;
            border: 1px solid #cbded0;
        }
        div.stButton > button[kind="primary"] {
            background: #15803d;
            color: white;
            border: none;
        }
        div.stButton > button[kind="primary"]:hover {
            background: #166534;
            color: white;
        }
        div[data-testid="stMetric"] {
            background: #f0fdf4;
            padding: 16px;
            border: 1px solid #dcfce7;
            border-radius: 12px;
        }
        div[data-testid="stRadio"] > div {gap: 8px;}
        div[data-testid="stRadio"] label {
            background: white;
            border: 1px solid #dce9df;
            border-radius: 9px;
            padding: 8px 13px;
        }
        hr {border-color: #dce9df;}
        </style>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# STOCK DATA
# =========================================================

def get_stock_data(db):
    stock_ref = (
        db.collection(STOCK_COLLECTION).document(STOCK_DOCUMENT)
    )

    stock_doc = stock_ref.get()

    if not stock_doc.exists:
        return {}, {}

    stock_data = stock_doc.to_dict() or {}
    quantities = stock_data.get("total_stock", {}) or {}
    units = stock_data.get("stock_units", {}) or {}

    if not isinstance(quantities, dict):
        quantities = {}

    if not isinstance(units, dict):
        units = {}

    return quantities, units


def format_stock_quantity(quantity, unit):
    try:
        quantity = float(quantity or 0)
    except (ValueError, TypeError):
        quantity = 0

    if quantity.is_integer():
        quantity = int(quantity)

    unit_lower = str(unit).strip().lower()

    if unit_lower in ("1 kg packets", "1 kg packet"):
        return f"{quantity} (1 KG Packets)"

    if unit_lower in ("pieces", "piece"):
        return f"{quantity} pieces"

    return f"{quantity} {unit}"


def show_live_stock(db):
    st.markdown(
        f'<div class="section-heading">📦 {t("live_stock")}</div>',
        unsafe_allow_html=True
    )

    try:
        quantities, units = get_stock_data(db)

        if not quantities:
            st.info(t("no_stock"))
            return

        columns = st.columns(3)

        for index, item_name in enumerate(DISPLAY_ORDER):
            quantity = quantities.get(item_name, 0)
            unit = units.get(item_name, STOCK_ITEMS[item_name])

            display_quantity = format_stock_quantity(quantity, unit)

            try:
                numeric_quantity = float(quantity or 0)
            except (ValueError, TypeError):
                numeric_quantity = 0

            with columns[index % 3]:
                with st.container(border=True):
                    st.markdown(f"**{item_name}**")
                    st.metric(
                        label=t("stock_available"),
                        value=display_quantity
                    )

                    if numeric_quantity <= 0:
                        st.error(t("out_of_stock"))
                    elif numeric_quantity < 20:
                        st.warning("⚠️ " + t("limited_stock"))
                    else:
                        st.success(t("available"))

        st.caption("Live stock is refreshed automatically.")

    except Exception as error:
        st.error(f"Unable to load stock: {error}")


# =========================================================
# PUBLISHED SCHEDULE DISPLAY
# =========================================================

def show_published_schedules(db, beneficiary):
    st.markdown(
        f'<div class="section-heading">📅 {t("published_schedules")}</div>',
        unsafe_allow_html=True
    )

    try:
        schedules = get_eligible_schedules(db, beneficiary)

        if not schedules:
            st.info(t("no_schedule"))
            return

        for schedule in schedules:
            with st.container(border=True):
                category = schedule.get("category", "General")

                if normalize_category(category) == "special":
                    category = beneficiary.get("category", "Special")

                st.subheader(
                    format_schedule_date(schedule.get("date"))
                )

                st.markdown(f"**👥 {t('category')}: {category}**")

                session_name = schedule.get("session", "")
                session_label = (
                    t("morning")
                    if session_name == "Morning"
                    else t("afternoon")
                )

                start_time = (
                    schedule.get("start_time")
                    or schedule.get("opening_time")
                    or ""
                )

                end_time = (
                    schedule.get("end_time")
                    or schedule.get("closing_time")
                    or ""
                )

                st.write(
                    f"**{session_label}:** {start_time} - {end_time}"
                )

                duration = schedule.get("slot_duration", "")
                if duration:
                    st.caption(
                        f"{t('slot_duration')}: {duration} minutes"
                    )

    except Exception as error:
        st.error(f"Unable to load schedules: {error}")


# =========================================================
# DASHBOARD HOME
# =========================================================

def show_home_content(beneficiary):
    name = beneficiary.get("name", "Beneficiary")

    st.markdown(
        f'<div class="section-heading">🏠 {t("dashboard")}</div>',
        unsafe_allow_html=True
    )

    st.markdown(f"### {t('welcome')}, {name}")
    st.write(t("dashboard_message"))
    st.divider()

    with st.container(border=True):
        st.markdown(f"### 👤 {t('profile')}")

        st.write(f"**{t('name')}:** {beneficiary.get('name', '')}")
        st.write(
            f"**{t('bpl_number')}:** {get_beneficiary_id(beneficiary)}"
        )
        st.write(
            f"**{t('category')}:** "
            f"{beneficiary.get('category', 'General')}"
        )
        st.write(
            f"**Family Members:** "
            f"{beneficiary.get('family_members', 1)}"
        )


def show_home_page(beneficiary):
    show_home_content(beneficiary)


# =========================================================
# NOTIFICATION TRANSLATION HELPERS
# =========================================================

NOTIFICATION_TITLES = {
    "Stock Updated": {
        "en": "Stock Updated",
        "kn": "ಸ್ಟಾಕ್ ನವೀಕರಿಸಲಾಗಿದೆ",
        "hi": "स्टॉक अपडेट किया गया"
    },
    "Low Stock": {
        "en": "Low Stock Alert",
        "kn": "ಕಡಿಮೆ ಸ್ಟಾಕ್ ಎಚ್ಚರಿಕೆ",
        "hi": "कम स्टॉक चेतावनी"
    },
    "Out of Stock": {
        "en": "Out of Stock Alert",
        "kn": "ಸ್ಟಾಕ್ ಖಾಲಿಯಾಗಿದೆ",
        "hi": "स्टॉक खत्म"
    },
    "Schedule Published": {
        "en": "New Ration Schedule Published",
        "kn": "ಹೊಸ ಪಡಿತರ ವೇಳಾಪಟ್ಟಿ ಪ್ರಕಟಿಸಲಾಗಿದೆ",
        "hi": "नई राशन वितरण समय-सारणी प्रकाशित"
    },
    "Booking Update": {
        "en": "Booking Update",
        "kn": "ಬುಕಿಂಗ್ ನವೀಕರಣ",
        "hi": "बुकिंग अपडेट"
    },
    "Queue Update": {
        "en": "Queue Update",
        "kn": "ಸರತಿ ಸಾಲಿನ ನವೀಕರಣ",
        "hi": "कतार अपडेट"
    }
}

ITEM_TRANSLATIONS = {
    "Rice": {"en": "Rice", "kn": "ಅಕ್ಕಿ", "hi": "चावल"},
    "Ragi": {"en": "Ragi", "kn": "ರಾಗಿ", "hi": "रागी"},
    "Wheat": {"en": "Wheat", "kn": "ಗೋಧಿ", "hi": "गेहूं"},
    "Pulses / Dal": {"en": "Pulses / Dal", "kn": "ಬೇಳೆ", "hi": "दाल"},
    "Soap": {"en": "Soap", "kn": "ಸಾಬೂನು", "hi": "साबुन"},
    "Cooking Oil": {
        "en": "Cooking Oil",
        "kn": "ಅಡುಗೆ ಎಣ್ಣೆ",
        "hi": "खाने का तेल"
    }
}

UNIT_TRANSLATIONS = {
    "KG": {"en": "KG", "kn": "ಕೆ.ಜಿ.", "hi": "किलो"},
    "1 KG Packets": {
        "en": "1 KG Packets",
        "kn": "1 ಕೆ.ಜಿ. ಪ್ಯಾಕೆಟ್‌ಗಳು",
        "hi": "1 किलो पैकेट"
    },
    "Pieces": {
        "en": "Pieces",
        "kn": "ತುಂಡುಗಳು",
        "hi": "टुकड़े"
    }
}


def translate_item_name(item, language):
    item = str(item or "")
    return ITEM_TRANSLATIONS.get(item, {}).get(language, item)


def translate_unit_name(unit, language):
    unit = str(unit or "")
    return UNIT_TRANSLATIONS.get(unit, {}).get(language, unit)


def get_notification_identifiers(beneficiary):
    return get_beneficiary_identifiers(beneficiary)


def get_notification_quantity(notification):
    for field in (
        "new_quantity", "quantity",
        "updated_quantity", "available_quantity"
    ):
        value = notification.get(field)
        if value is not None:
            return value

    return None


def translate_stock_notification(notification, language):
    item = (
        notification.get("item")
        or notification.get("stock_item")
        or notification.get("item_name")
        or notification.get("product")
        or ""
    )

    previous_quantity = notification.get(
        "previous_quantity",
        notification.get("old_quantity")
    )

    new_quantity = get_notification_quantity(notification)

    unit = notification.get(
        "unit",
        notification.get("stock_unit", "")
    )

    item_label = translate_item_name(item, language)
    unit_label = translate_unit_name(unit, language)

    try:
        numeric_quantity = float(new_quantity or 0)
    except (ValueError, TypeError):
        numeric_quantity = None

    category = str(notification.get("category", "")).lower()
    title_original = str(notification.get("title", "")).lower()

    if (
        "out" in category
        or "empty" in category
        or "out of stock" in title_original
        or numeric_quantity == 0
    ):
        title_key = "Out of Stock"
    elif (
        "low" in category
        or "low stock" in title_original
        or (
            numeric_quantity is not None
            and 0 < numeric_quantity < 20
        )
    ):
        title_key = "Low Stock"
    else:
        title_key = "Stock Updated"

    title = NOTIFICATION_TITLES[title_key][language]

    if language == "kn":
        if title_key == "Out of Stock":
            message = f"{item_label} ಸ್ಟಾಕ್ ಖಾಲಿಯಾಗಿದೆ."
        elif title_key == "Low Stock":
            message = f"{item_label} ಸ್ಟಾಕ್ ಕಡಿಮೆಯಾಗಿದೆ."
        else:
            message = f"{item_label} ಸ್ಟಾಕ್ ಅನ್ನು ನವೀಕರಿಸಲಾಗಿದೆ."

        if previous_quantity is not None and new_quantity is not None:
            message += (
                f"\nಹಿಂದಿನ ಪ್ರಮಾಣ: {previous_quantity} {unit_label}"
                f"\nಹೊಸ ಪ್ರಮಾಣ: {new_quantity} {unit_label}"
            )
        elif new_quantity is not None:
            message += (
                f"\nಲಭ್ಯವಿರುವ ಪ್ರಮಾಣ: {new_quantity} {unit_label}"
            )

    elif language == "hi":
        if title_key == "Out of Stock":
            message = f"{item_label} का स्टॉक खत्म हो गया है।"
        elif title_key == "Low Stock":
            message = f"{item_label} का स्टॉक कम है।"
        else:
            message = f"{item_label} का स्टॉक अपडेट किया गया है।"

        if previous_quantity is not None and new_quantity is not None:
            message += (
                f"\nपिछली मात्रा: {previous_quantity} {unit_label}"
                f"\nनई मात्रा: {new_quantity} {unit_label}"
            )
        elif new_quantity is not None:
            message += (
                f"\nउपलब्ध मात्रा: {new_quantity} {unit_label}"
            )

    else:
        if title_key == "Out of Stock":
            message = f"{item_label} is out of stock."
        elif title_key == "Low Stock":
            message = f"{item_label} stock is running low."
        else:
            message = f"{item_label} stock has been updated."

        if previous_quantity is not None and new_quantity is not None:
            message += (
                f"\nPrevious quantity: {previous_quantity} {unit_label}"
                f"\nUpdated quantity: {new_quantity} {unit_label}"
            )
        elif new_quantity is not None:
            message += (
                f"\nAvailable quantity: {new_quantity} {unit_label}"
            )

    return title, message


def translate_queue_notification(notification, language):
    """
    Queue status notifications are broadcast to all beneficiaries.
    Do not show the original beneficiary name, BPL number, token,
    booking ID, or personalized message to other beneficiaries.
    """

    status = str(
        notification.get("status")
        or notification.get("new_status")
        or notification.get("queue_status")
        or ""
    ).strip().lower()

    messages = {
        "en": {
            "waiting": (
                "Queue Update",
                "The ration distribution queue has been updated. "
                "A beneficiary is now waiting."
            ),
            "serving": (
                "Queue Update",
                "Ration distribution is currently in progress."
            ),
            "completed": (
                "Queue Update",
                "A ration collection has been completed successfully."
            ),
            "missed": (
                "Queue Update",
                "A queue entry has been marked as missed."
            ),
            "cancelled": (
                "Queue Update",
                "A queue entry has been cancelled."
            ),
            "booked": (
                "Queue Update",
                "A new ration collection booking has been registered."
            )
        },
        "kn": {
            "waiting": (
                "ಸರತಿ ಸಾಲಿನ ನವೀಕರಣ",
                "ರೇಷನ್ ವಿತರಣೆಯ ಸರತಿ ಸಾಲಿನಲ್ಲಿ ಫಲಾನುಭವಿಯೊಬ್ಬರು ಕಾಯುತ್ತಿದ್ದಾರೆ."
            ),
            "serving": (
                "ಸರತಿ ಸಾಲಿನ ನವೀಕರಣ",
                "ಪ್ರಸ್ತುತ ರೇಷನ್ ವಿತರಣೆ ನಡೆಯುತ್ತಿದೆ."
            ),
            "completed": (
                "ಸರತಿ ಸಾಲಿನ ನವೀಕರಣ",
                "ರೇಷನ್ ವಿತರಣೆ ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡಿದೆ."
            ),
            "missed": (
                "ಸರತಿ ಸಾಲಿನ ನವೀಕರಣ",
                "ಸರತಿ ಸಾಲಿನ ದಾಖಲೆಯನ್ನು ತಪ್ಪಿದ ಸ್ಥಿತಿಗೆ ಬದಲಾಯಿಸಲಾಗಿದೆ."
            ),
            "cancelled": (
                "ಸರತಿ ಸಾಲಿನ ನವೀಕರಣ",
                "ಸರತಿ ಸಾಲಿನ ದಾಖಲೆಯನ್ನು ರದ್ದುಗೊಳಿಸಲಾಗಿದೆ."
            ),
            "booked": (
                "ಸರತಿ ಸಾಲಿನ ನವೀಕರಣ",
                "ಹೊಸ ರೇಷನ್ ವಿತರಣೆಯ ಬುಕಿಂಗ್ ದಾಖಲಾಗಿದೆ."
            )
        },
        "hi": {
            "waiting": (
                "कतार अपडेट",
                "राशन वितरण की कतार में एक लाभार्थी प्रतीक्षा कर रहा है।"
            ),
            "serving": (
                "कतार अपडेट",
                "वर्तमान में राशन वितरण किया जा रहा है।"
            ),
            "completed": (
                "कतार अपडेट",
                "राशन वितरण सफलतापूर्वक पूरा हो गया है।"
            ),
            "missed": (
                "कतार अपडेट",
                "कतार की एक प्रविष्टि को छूटा हुआ चिह्नित किया गया है।"
            ),
            "cancelled": (
                "कतार अपडेट",
                "कतार की एक प्रविष्टि रद्द कर दी गई है।"
            ),
            "booked": (
                "कतार अपडेट",
                "नई राशन बुकिंग दर्ज की गई है।"
            )
        }
    }

    language_messages = messages.get(language, messages["en"])

    if status in language_messages:
        return language_messages[status]

    return (
        NOTIFICATION_TITLES["Queue Update"][language],
        {
            "en": "The ration distribution queue has been updated.",
            "kn": "ರೇಷನ್ ವಿತರಣೆಯ ಸರತಿ ಸಾಲನ್ನು ನವೀಕರಿಸಲಾಗಿದೆ.",
            "hi": "राशन वितरण की कतार अपडेट की गई है।"
        }[language]
    )


def translate_legacy_schedule_notification(
    notification,
    language,
    db
):
    group_id = notification.get("group_id")

    if not group_id or db is None:
        return None

    try:
        docs = (
            db.collection(SCHEDULE_COLLECTION)
            .where("group_id", "==", group_id)
            .stream()
        )

        schedules = [doc.to_dict() or {} for doc in docs]

        if not schedules:
            return None

        schedules.sort(
            key=lambda item: (
                str(item.get("date", "")),
                0 if item.get("session") == "Morning" else 1
            )
        )

        lines = []

        for schedule in schedules:
            parsed_date = parse_schedule_date(schedule.get("date"))

            date_text = (
                parsed_date.strftime("%d %B %Y")
                if parsed_date
                else str(schedule.get("date", ""))
            )

            day = schedule.get("day", "")
            session = schedule.get("session", "")
            start_time = schedule.get("start_time", "")
            end_time = schedule.get("end_time", "")
            category = schedule.get("category", "")

            if category == "General":
                category_text = {
                    "en": "General",
                    "kn": "ಸಾಮಾನ್ಯ",
                    "hi": "सामान्य"
                }[language]
            else:
                category_text = {
                    "en": "Senior Citizens and Persons with Disabilities",
                    "kn": "ಹಿರಿಯ ನಾಗರಿಕರು ಮತ್ತು ವಿಕಲಚೇತನರು",
                    "hi": "वरिष्ठ नागरिक और दिव्यांग व्यक्ति"
                }[language]

            session_text = {
                "Morning": {
                    "en": "Morning",
                    "kn": "ಬೆಳಿಗ್ಗೆ",
                    "hi": "सुबह"
                },
                "Afternoon": {
                    "en": "Afternoon",
                    "kn": "ಮಧ್ಯಾಹ್ನ",
                    "hi": "दोपहर"
                }
            }.get(session, {}).get(language, session)

            lines.append(
                f"{day}: {date_text} | {category_text} | "
                f"{session_text}: {start_time} - {end_time}"
            )

        if language == "kn":
            return (
                "ಹೊಸ ಪಡಿತರ ವೇಳಾಪಟ್ಟಿ ಪ್ರಕಟಿಸಲಾಗಿದೆ",
                "ಹೊಸ ಪಡಿತರ ವಿತರಣಾ ವೇಳಾಪಟ್ಟಿಯನ್ನು ಪ್ರಕಟಿಸಲಾಗಿದೆ. "
                "ಟೋಕನ್ ಬುಕ್ ಮಾಡುವ ಮೊದಲು ನಿಮಗೆ ಅನ್ವಯಿಸುವ ದಿನಾಂಕ "
                "ಮತ್ತು ಸಮಯವನ್ನು ಪರಿಶೀಲಿಸಿ.\n\n"
                + "\n".join(lines)
            )

        if language == "hi":
            return (
                "नई राशन वितरण समय-सारणी प्रकाशित",
                "नई राशन वितरण समय-सारणी प्रकाशित की गई है। "
                "टोकन बुक करने से पहले अपनी पात्र तारीख और समय "
                "जांच लें।\n\n"
                + "\n".join(lines)
            )

        return (
            "New Ration Schedule Published",
            "A new ration distribution schedule has been published. "
            "Please check your eligible date and session before "
            "booking your token.\n\n"
            + "\n".join(lines)
        )

    except Exception:
        return None


def is_queue_notification(notification):
    notification_type = str(
        notification.get("notification_type")
        or notification.get("type")
        or notification.get("category")
        or ""
    ).strip().lower()

    title = str(notification.get("title", "")).strip().lower()

    return (
        "queue" in notification_type
        or "queue" in title
        or (
            "status" in notification_type
            and notification.get("status") is not None
        )
    )


def get_translated_notification(notification, db=None):
    language = get_language()

    # Queue messages are translated into general broadcast messages.
    # This prevents exposing the original beneficiary's personal details.
    if is_queue_notification(notification):
        return translate_queue_notification(notification, language)

    saved_translations = notification.get("translations", {})

    if isinstance(saved_translations, dict):
        selected = saved_translations.get(language, {})

        if isinstance(selected, dict):
            saved_title = selected.get("title")
            saved_message = selected.get("message")

            if saved_title and saved_message:
                return saved_title, saved_message

    category = str(
        notification.get("category", "")
    ).strip().lower()

    original_title = str(
        notification.get("title", "")
    ).strip()

    combined_type = f"{category} {original_title}".lower()

    stock_fields_present = any(
        notification.get(field) is not None
        for field in (
            "item", "stock_item", "item_name",
            "new_quantity", "quantity", "updated_quantity"
        )
    )

    if stock_fields_present or "stock" in combined_type:
        return translate_stock_notification(notification, language)

    if "schedule" in combined_type or notification.get("group_id"):
        translated_schedule = translate_legacy_schedule_notification(
            notification, language, db
        )

        if translated_schedule:
            return translated_schedule

    title_key = None

    for key in NOTIFICATION_TITLES:
        if (
            original_title.lower() == key.lower()
            or category == key.lower()
            or key.lower() in combined_type
        ):
            title_key = key
            break

    title = (
        NOTIFICATION_TITLES[title_key][language]
        if title_key
        else original_title
    )

    message = notification.get("message", "")

    if not message and title_key == "Schedule Published":
        message = {
            "en": "A new ration distribution schedule has been published.",
            "kn": "ಹೊಸ ಪಡಿತರ ವಿತರಣಾ ವೇಳಾಪಟ್ಟಿಯನ್ನು ಪ್ರಕಟಿಸಲಾಗಿದೆ.",
            "hi": "नई राशन वितरण समय-सारणी प्रकाशित की गई है।"
        }[language]

    return title, message


# =========================================================
# LOAD BROADCAST NOTIFICATIONS
# =========================================================

def is_broadcast_notification(notification):
    """
    Show stock, low-stock, out-of-stock, schedule and queue
    notifications to every beneficiary.

    Do not broadcast unrelated personal booking notifications.
    """

    notification_type = str(
        notification.get("notification_type")
        or notification.get("type")
        or notification.get("category")
        or ""
    ).strip().lower()

    title = str(notification.get("title", "")).strip().lower()

    combined = f"{notification_type} {title}"

    if is_queue_notification(notification):
        return True

    if "stock" in combined:
        return True

    if "schedule" in combined:
        return True

    # Also support older stock notifications identified by fields.
    stock_fields = (
        "item", "stock_item", "item_name",
        "new_quantity", "updated_quantity"
    )

    if any(notification.get(field) is not None for field in stock_fields):
        return True

    return False


def load_notifications(db, beneficiary):
    """
    Broadcast notifications are loaded for all beneficiaries.
    Personal booking notifications remain private to their owner.
    """

    notifications = []

    try:
        docs = db.collection(NOTIFICATION_COLLECTION).stream()

        identifiers = get_notification_identifiers(beneficiary)

        for doc in docs:
            data = doc.to_dict() or {}
            data["id"] = doc.id

            # Public notifications: stock, schedules and queue updates.
            if is_broadcast_notification(data):
                notifications.append(data)
                continue

            # Other notification types remain beneficiary-specific.
            stored_identifiers = set()

            for field in (
                "beneficiary_id",
                "bpl_number",
                "ration_card_number",
                "user_id",
                "beneficiary_doc_id",
                "beneficiary_document_id"
            ):
                value = data.get(field)

                if value is not None and str(value).strip():
                    stored_identifiers.add(str(value).strip())

            if identifiers.intersection(stored_identifiers):
                notifications.append(data)

        notifications.sort(
            key=lambda item: (
                item.get("created_at").timestamp()
                if hasattr(item.get("created_at"), "timestamp")
                else 0
            ),
            reverse=True
        )

        return notifications

    except Exception as error:
        st.error(f"Unable to load notifications: {error}")
        return []


# =========================================================
# MARK NOTIFICATION AS READ
# =========================================================

def mark_notification_as_read(db, notification_id):
    (
        db.collection(NOTIFICATION_COLLECTION)
        .document(notification_id)
        .update({
            "is_read": True,
            "read_at": datetime.now()
        })
    )


# =========================================================
# NOTIFICATION DATE FORMAT
# =========================================================

def format_notification_date(value):
    if not value:
        return ""

    if hasattr(value, "strftime"):
        return value.strftime("%d %B %Y, %I:%M %p")

    if hasattr(value, "to_datetime"):
        try:
            return value.to_datetime().strftime(
                "%d %B %Y, %I:%M %p"
            )
        except Exception:
            pass

    return str(value)


# =========================================================
# SHOW NOTIFICATIONS
# =========================================================

def show_notifications(db, beneficiary):
    st.markdown(
        f'<div class="section-heading">🔔 {t("notifications")}</div>',
        unsafe_allow_html=True
    )

    notifications = load_notifications(db, beneficiary)

    if not notifications:
        st.info(t("no_notifications"))
        return

    unread_count = sum(
        1 for notification in notifications
        if not notification.get("is_read", False)
    )

    read_count = len(notifications) - unread_count

    count_col1, count_col2 = st.columns(2)

    with count_col1:
        st.metric(t("unread"), unread_count)

    with count_col2:
        st.metric(t("read"), read_count)

    st.divider()

    for notification in notifications:
        title, message = get_translated_notification(
            notification, db
        )

        is_read = bool(notification.get("is_read", False))

        with st.container(border=True):
            if is_read:
                st.caption("✅ " + t("read"))
            else:
                st.caption("🔵 " + t("unread"))

            st.markdown(f"**{title}**")

            if message:
                st.write(message)

            created_at = format_notification_date(
                notification.get("created_at")
            )

            if created_at:
                st.caption(
                    f"{t('notification_date')}: {created_at}"
                )

            if not is_read:
                if st.button(
                    "✓ " + t("mark_read"),
                    key=f"mark_read_{notification['id']}",
                    use_container_width=True
                ):
                    try:
                        mark_notification_as_read(
                            db, notification["id"]
                        )
                        st.success(t("read"))
                        st.rerun()

                    except Exception as error:
                        st.error(
                            f"Unable to update notification: {error}"
                        )


# =========================================================
# BOOKING PAGE
# =========================================================

def show_booking_page(db, beneficiary):
    st.markdown(
        f'<div class="section-heading">🎟️ {t("book_token")}</div>',
        unsafe_allow_html=True
    )

    bookings = get_my_bookings(db, beneficiary)

    if has_active_booking(bookings):
        st.warning(t("already_booked"))
        return

    schedules = get_eligible_schedules(db, beneficiary)

    if not schedules:
        st.info(t("no_schedule"))
        return

    schedule_labels = {}

    for schedule in schedules:
        session = schedule.get("session", "")

        label = (
            format_schedule_date(schedule.get("date"))
            + " | "
            + session
            + " | "
            + str(schedule.get("category", ""))
        )

        schedule_labels[label] = schedule

    selected_label = st.selectbox(
        t("select_schedule"),
        list(schedule_labels.keys()),
        key="booking_schedule_selector"
    )

    schedule = schedule_labels[selected_label]

    st.markdown("### 📅 " + t("published_schedules"))
    st.subheader(format_schedule_date(schedule.get("date")))

    category = schedule.get("category", "General")

    if normalize_category(category) == "special":
        category = beneficiary.get("category", "Special")

    st.write(f"**👥 {t('category')}: {category}**")

    session_name = schedule.get("session", "")
    session_label = (
        t("morning")
        if session_name == "Morning"
        else t("afternoon")
    )

    start_time = (
        schedule.get("start_time")
        or schedule.get("opening_time")
        or ""
    )

    end_time = (
        schedule.get("end_time")
        or schedule.get("closing_time")
        or ""
    )

    st.write(
        f"**{t('session_time')}:** "
        f"{session_label} | {start_time} - {end_time}"
    )

    duration = schedule.get("slot_duration", 10)
    st.caption(f"{t('slot_duration')}: {duration} minutes")

    available_slots = get_available_slot_labels(db, schedule)

    if not available_slots:
        st.warning("No available time slots for this session.")
        return

    slot_time = st.selectbox(
        t("select_slot"),
        available_slots,
        key=f"available_slot_{schedule['id']}"
    )

    st.divider()
    st.markdown(f"### {t('free_items')}")

    free_col1, free_col2 = st.columns(2)

    with free_col1:
        st.checkbox(
            "Rice",
            value=True,
            disabled=True,
            key="free_rice"
        )

    with free_col2:
        st.checkbox(
            "Ragi",
            value=True,
            disabled=True,
            key="free_ragi"
        )

    selected_items = FREE_ITEMS.copy()

    st.divider()
    st.markdown(f"### {t('paid_items')}")

    paid_col1, paid_col2 = st.columns(2)

    for index, item in enumerate(PAID_ITEMS):
        with (paid_col1 if index % 2 == 0 else paid_col2):
            if st.checkbox(item, key=f"paid_item_{item}"):
                selected_items.append(item)

    paid_selected = [
        item for item in selected_items if item in PAID_ITEMS
    ]

    st.write(f"{len(paid_selected)} / 2 paid items selected")
    st.divider()

    st.write(f"{t('total_amount')}: ₹{TOTAL_RATION_AMOUNT}")

    if st.button(
        t("confirm_booking"),
        type="primary",
        use_container_width=True
    ):
        if len(paid_selected) != 2:
            st.error(t("choose_two"))
        else:
            st.session_state["payment_pending"] = {
                "schedule": schedule,
                "slot_time": slot_time,
                "selected_items": selected_items
            }

            st.session_state["selected_page"] = "payment"
            st.rerun()


# =========================================================
# PAYMENT PAGE
# =========================================================

def show_payment_page(db, beneficiary):
    st.markdown(
        f'<div class="section-heading">💳 {t("payment_title")}</div>',
        unsafe_allow_html=True
    )

    pending = st.session_state.get("payment_pending")

    if not pending:
        st.error("No pending payment found.")

        if st.button("Back to Booking"):
            st.session_state["selected_page"] = "book"
            st.rerun()

        return

    pending["selected_items"] = list(dict.fromkeys(
        FREE_ITEMS + [
            item for item in pending.get("selected_items", [])
            if item in PAID_ITEMS
        ]
    ))

    payment_reference = st.session_state.get("payment_reference")

    if not payment_reference:
        payment_reference = generate_transaction_id()
        st.session_state["payment_reference"] = payment_reference

    with st.container(border=True):
        st.markdown(f"### {t('payment_summary')}")

        st.write(f"**{t('total_amount')}:** ₹{TOTAL_RATION_AMOUNT}")
        st.write(f"**{t('payment_mode')}:** UPI")
        st.write(
            f"**{t('beneficiary')}:** {beneficiary.get('name', '')}"
        )
        st.write(
            f"**{t('items')}:** {', '.join(pending['selected_items'])}"
        )
        st.write(
            f"**{t('date')}:** "
            f"{format_schedule_date(pending['schedule'].get('date'))}"
        )
        st.write(f"**{t('time')}:** {pending['slot_time']}")

    st.divider()
    st.markdown(f"### 📱 {t('scan_pay')}")

    qr_col1, qr_col2, qr_col3 = st.columns([1, 2, 1])

    with qr_col2:
        qr_image = generate_payment_qr(payment_reference)

        st.image(
            qr_image,
            caption=t("scan_instruction"),
            use_container_width=True
        )

        st.write(f"**{t('payment_reference')}:**")
        st.code(payment_reference)

        st.markdown(
            "<h2 style='text-align:center;color:#15803d;'>₹100</h2>",
            unsafe_allow_html=True
        )

    st.divider()

    if st.button(
        t("pay_now"),
        type="primary",
        use_container_width=True
    ):
        transaction_id = payment_reference

        success, message, booking = create_booking(
            db,
            beneficiary,
            pending["schedule"],
            pending["slot_time"],
            pending["selected_items"],
            get_my_bookings(db, beneficiary),
            transaction_id
        )

        if success:
            st.session_state["payment_success"] = {
                "transaction_id": transaction_id,
                "booking": booking
            }

            st.session_state.pop("payment_pending", None)
            st.session_state.pop("payment_reference", None)
            st.session_state["selected_page"] = "ticket"

            st.success(t("payment_success"))
            st.rerun()
        else:
            st.error(message)


# =========================================================
# LIVE STOCK PAGE
# =========================================================

def show_stock_refresh(db):
    if hasattr(st, "fragment"):
        @st.fragment(run_every=5)
        def refresh_stock():
            show_live_stock(db)

        refresh_stock()
    else:
        show_live_stock(db)


# =========================================================
# MY TICKET
# =========================================================

def show_my_ticket(db, beneficiary):
    st.markdown(
        f'<div class="section-heading">🎫 {t("my_ticket")}</div>',
        unsafe_allow_html=True
    )

    bookings = get_my_bookings(db, beneficiary)

    if not bookings:
        st.info(t("no_ticket"))
        return

    active = [
        booking for booking in bookings
        if booking.get("status") != "Cancelled"
    ]

    if not active:
        st.info(t("no_ticket"))
        return

    booking = active[0]

    with st.container(border=True):
        st.markdown(f"### {t('ticket_details')}")

        st.write(
            f"**{t('token_number')}:** "
            f"{booking.get('token_number', 'Not Assigned')}"
        )
        st.write(
            f"**{t('name')}:** "
            f"{booking.get('beneficiary_name', '')}"
        )
        st.write(
            f"**{t('bpl_number')}:** "
            f"{booking.get('bpl_number', '')}"
        )
        st.write(
            f"**{t('category')}:** "
            f"{booking.get('category', '')}"
        )
        st.write(
            f"**{t('date')}:** "
            f"{format_schedule_date(booking.get('schedule_date'))}"
        )
        st.write(
            f"**{t('time')}:** {booking.get('slot_time', '')}"
        )

        ticket_items = list(dict.fromkeys(
            FREE_ITEMS + booking.get("selected_items", [])
        ))

        st.write(
            f"**{t('items')}:** {', '.join(ticket_items)}"
        )
        st.write(
            f"**{t('total_amount')}:** "
            f"₹{booking.get('total_amount', 100)}"
        )
        st.write(
            f"**{t('booking_status')}:** "
            f"{booking.get('status', 'Booked')}"
        )
        st.write(
            f"**{t('payment_status')}:** "
            f"{booking.get('payment_status', 'Not Available')}"
        )
        st.write(
            f"**{t('transaction_id')}:** "
            f"{booking.get('transaction_id', 'N/A')}"
        )


# =========================================================
# PROFILE
# =========================================================

def show_profile(beneficiary):
    st.markdown(
        f'<div class="section-heading">👤 {t("profile")}</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):
        st.write(
            f"**{t('name')}:** {beneficiary.get('name', '')}"
        )
        st.write(
            f"**{t('bpl_number')}:** {get_beneficiary_id(beneficiary)}"
        )
        st.write(
            f"**{t('category')}:** "
            f"{beneficiary.get('category', 'General')}"
        )
        st.write(
            f"**Family Members:** "
            f"{beneficiary.get('family_members', 1)}"
        )


# =========================================================
# LOGOUT
# =========================================================

def logout():
    for key in (
        "beneficiary",
        "beneficiary_details",
        "selected_page",
        "payment_pending",
        "payment_success",
        "payment_reference",
        "beneficiary_category",
        "portal",
        "language",
        "beneficiary_doc_id",
        "beneficiary_document_id",
        "document_id"
    ):
        st.session_state.pop(key, None)

    st.rerun()


# =========================================================
# MAIN BENEFICIARY DASHBOARD
# =========================================================

def show_beneficiary_dashboard():
    beneficiary = get_beneficiary_details()

    if not isinstance(beneficiary, dict) or not beneficiary:
        return

    try:
        db = get_database()

        if db is None:
            st.error("Unable to connect to Firebase.")
            return

    except Exception as error:
        st.error(f"Firebase connection failed: {error}")
        return

    apply_beneficiary_design()

    st.markdown(
        """
        <div class="main-header">
            <h1>🌾 Smart Ration-BPL</h1>
            <p>Beneficiary Portal | Fair Price Shop Management</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    language_options = {
        "English": "en",
        "ಕನ್ನಡ": "kn",
        "हिन्दी": "hi"
    }

    current_language = get_language()

    current_label = next(
        (
            label
            for label, code in language_options.items()
            if code == current_language
        ),
        "English"
    )

    top_col1, top_col2 = st.columns([4, 1])

    with top_col1:
        st.markdown(
            f"**{t('welcome')}, "
            f"{beneficiary.get('name', 'Beneficiary')}**"
        )

    with top_col2:
        selected_language = st.selectbox(
            "🌐 Language",
            list(language_options.keys()),
            index=list(language_options.keys()).index(current_label),
            key="beneficiary_language_selector"
        )

    new_language = language_options[selected_language]

    if new_language != current_language:
        st.session_state["language"] = new_language
        st.rerun()

    st.divider()

    page_options = {
        t("dashboard"): "dashboard",
        t("live_stock"): "stock",
        t("book_token"): "book",
        t("my_ticket"): "ticket",
        t("notifications"): "notifications",
        t("profile"): "profile"
    }

    current_page = st.session_state.get(
        "selected_page", "dashboard"
    )

    valid_pages = (
        "dashboard", "stock", "book", "ticket",
        "notifications", "profile", "payment"
    )

    if current_page not in valid_pages:
        current_page = "dashboard"

    visible_page = "book" if current_page == "payment" else current_page
    page_labels = list(page_options.keys())

    current_nav_label = next(
        (
            label for label, value in page_options.items()
            if value == visible_page
        ),
        t("dashboard")
    )

    selected_label = st.radio(
        "Navigation",
        page_labels,
        index=page_labels.index(current_nav_label),
        horizontal=True,
        label_visibility="collapsed",
        key="beneficiary_horizontal_navigation"
    )

    selected_page = page_options[selected_label]

    if current_page != "payment":
        st.session_state["selected_page"] = selected_page

    logout_col1, logout_col2 = st.columns([5, 1])

    with logout_col2:
        if st.button("↪ " + t("logout"), use_container_width=True):
            logout()

    st.divider()

    actual_page = st.session_state.get(
        "selected_page", "dashboard"
    )

    if actual_page == "dashboard":
        show_home_page(beneficiary)

    elif actual_page == "stock":
        show_stock_refresh(db)

    elif actual_page == "book":
        show_booking_page(db, beneficiary)

    elif actual_page == "payment":
        show_payment_page(db, beneficiary)

    elif actual_page == "ticket":
        show_my_ticket(db, beneficiary)

    elif actual_page == "notifications":
        show_notifications(db, beneficiary)

    elif actual_page == "profile":
        show_profile(beneficiary)
