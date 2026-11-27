
import secrets
import string
from datetime import datetime


# ==========================================
# TOKEN GENERATION
# ==========================================

def generate_unique_token(db):

    """
    Generates a random 3-character alphanumeric token.

    Examples:
    U1M, D5C, A7W, X3Q
    """

    bookings_ref = db.collection("bookings")

    existing_tokens = set()

    for document in bookings_ref.stream():

        booking = document.to_dict() or {}

        token = booking.get("token")

        if token:
            existing_tokens.add(str(token).strip().upper())

    characters = string.ascii_uppercase + string.digits

    for attempt in range(100):

        token = "".join(
            secrets.choice(characters)
            for _ in range(3)
        )

        if token not in existing_tokens:
            return token

    raise Exception(
        "Unable to generate a unique token. Please try again."
    )


# ==========================================
# CREATE BOOKING
# ==========================================

def create_booking(db, booking_data):

    """
    Saves a beneficiary booking in Firestore.

    Does not deduct or modify stock.
    """

    if not isinstance(booking_data, dict):
        raise ValueError("Invalid booking information.")

    required_fields = [
        "name",
        "bpl_number",
        "beneficiary_id",
        "category",
        "schedule_id",
        "day",
        "date",
        "time"
    ]

    # Validate required fields

    for field in required_fields:

        value = booking_data.get(field)

        if value is None or str(value).strip() == "":
            raise ValueError(
                f"Missing required booking field: {field}"
            )

    # Generate unique token

    token = generate_unique_token(db)

    # Prepare booking record

    booking_record = {

        "token": token,

        "name": str(
            booking_data["name"]
        ).strip(),

        "bpl_number": str(
            booking_data["bpl_number"]
        ).strip().upper(),

        "beneficiary_id": str(
            booking_data["beneficiary_id"]
        ).strip(),

        "category": booking_data["category"],

        "schedule_id": booking_data["schedule_id"],

        "day": booking_data["day"],

        "date": booking_data["date"],

        "time": booking_data["time"],

        "session": booking_data.get(
            "session", ""
        ),

        "compulsory_items": booking_data.get(
            "compulsory_items", []
        ),

        "optional_items": booking_data.get(
            "optional_items", []
        ),

        "additional_amount": booking_data.get(
            "additional_amount", 100
        ),

        "payment_status": "Pending",

        "status": "Waiting",

        "created_at": datetime.now().isoformat()
    }

    # Save booking in Firestore

    document_ref = db.collection(
        "bookings"
    ).document()

    document_ref.set(booking_record)

    return {

        "success": True,

        "booking_id": document_ref.id,

        "token": token,

        "booking": booking_record
    }


# ==========================================
# GET BENEFICIARY BOOKINGS
# ==========================================

def get_beneficiary_bookings(db, bpl_number):

    """
    Returns all bookings belonging to a beneficiary.
    Latest bookings appear first.
    """

    if not bpl_number:
        return []

    bookings = []

    documents = db.collection(
        "bookings"
    ).stream()

    normalized_bpl = str(
        bpl_number
    ).strip().casefold()

    for document in documents:

        data = document.to_dict() or {}

        stored_bpl = str(
            data.get("bpl_number", "")
        ).strip().casefold()

        if stored_bpl == normalized_bpl:

            data["booking_id"] = document.id

            bookings.append(data)

    bookings.sort(
        key=lambda item: str(
            item.get("created_at", "")
        ),
        reverse=True
    )

    return bookings


# ==========================================
# GET PUBLISHED SCHEDULES
# ==========================================

def get_beneficiary_schedules(db, category):

    """
    Returns published schedules eligible
    for the beneficiary's category.
    """

    if not category:
        return []

    schedules = []

    documents = db.collection(
        "schedules"
    ).stream()

    for document in documents:

        data = document.to_dict() or {}

        eligible_categories = data.get(
            "eligible_categories", []
        )

        if isinstance(eligible_categories, str):
            eligible_categories = [
                eligible_categories
            ]

        if not isinstance(eligible_categories, list):
            continue

        if (
            data.get("status") == "Published"
            and category in eligible_categories
        ):

            data["schedule_id"] = document.id

            schedules.append(data)

    schedules.sort(
        key=lambda item: (
            str(item.get("date", "")),
            str(item.get("start_time", ""))
        )
    )

    return schedules
