import streamlit as st
from datetime import datetime, date, timedelta
import hashlib

from utils.database import initialize_firebase


# =========================================================
# CONFIGURATION
# =========================================================

SHOP_ID = "SHOP001"

SCHEDULE_COLLECTION = "schedules"
BOOKING_COLLECTION = "bookings"
BENEFICIARY_COLLECTION = "beneficiaries"
NOTIFICATION_COLLECTION = "notifications"

GENERAL_DURATION = 10
SPECIAL_DURATION = 15

SESSIONS = {
    "Morning": ("09:00 AM", "01:00 PM"),
    "Afternoon": ("02:00 PM", "05:00 PM")
}


def session_order(session_name):
    return {
        "Morning": 0,
        "Afternoon": 1
    }.get(session_name, 2)


# =========================================================
# STYLING
# =========================================================

def apply_schedule_styles():

    st.markdown("""
    <style>

    [data-testid="stSidebar"] {
        display: none;
    }

    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1150px;
    }

    .schedule-header {
        background: linear-gradient(120deg, #123c2a, #287a4b);
        padding: 28px;
        border-radius: 16px;
        color: white;
        margin-bottom: 25px;
    }

    .schedule-header h2 {
        color: white;
    }

    .schedule-card {
        background: #f4faf5;
        border: 1px solid #d7e9dc;
        padding: 18px;
        border-radius: 12px;
        margin-bottom: 12px;
    }

    .schedule-card h4 {
        color: #185c37;
    }

    .step-label {
        color: #287a4b;
        font-weight: 700;
        margin-bottom: 15px;
    }

    div.stButton > button {
        width: 100% !important;
        min-height: 54px !important;
        height: auto !important;
        padding: 12px 16px !important;
        white-space: normal !important;
        overflow-wrap: anywhere !important;
        overflow: visible !important;
        line-height: 1.4 !important;
        font-size: 15px !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
    }

    div.stButton > button p {
        white-space: normal !important;
        overflow-wrap: anywhere !important;
        line-height: 1.4 !important;
    }

    [data-testid="column"] {
        min-width: 0 !important;
    }

    [data-testid="stCheckbox"] label {
        white-space: normal !important;
        overflow-wrap: anywhere !important;
    }

    @media (max-width: 700px) {

        .main .block-container {
            padding-left: 12px;
            padding-right: 12px;
        }

        div.stButton > button {
            min-height: 58px !important;
            font-size: 14px !important;
            padding: 12px 8px !important;
        }

        .schedule-header {
            padding: 20px;
        }
    }

    </style>
    """, unsafe_allow_html=True)


# =========================================================
# SLOT GENERATION
# =========================================================

def generate_slots(start_time, end_time, duration=10):

    slots = []

    start = datetime.strptime(start_time, "%I:%M %p")
    end = datetime.strptime(end_time, "%I:%M %p")

    current = start

    while current + timedelta(minutes=duration) <= end:

        slot_end = current + timedelta(minutes=duration)

        slots.append({
            "start": current.strftime("%I:%M %p"),
            "end": slot_end.strftime("%I:%M %p"),
            "label": (
                f"{current.strftime('%I:%M %p')} - "
                f"{slot_end.strftime('%I:%M %p')}"
            ),
            "status": "Available"
        })

        current = slot_end

    return slots


# =========================================================
# BUILD THREE-DAY SCHEDULE
# =========================================================

def build_three_day_schedules(start_date):

    schedules = []

    group_id = f"SCHEDULE_{start_date.strftime('%Y%m%d')}"

    for day_number in range(1, 4):

        current_date = start_date + timedelta(days=day_number - 1)

        if day_number in [1, 2]:

            category = "General"
            eligible_categories = ["General"]
            duration = GENERAL_DURATION

        else:

            category = "Special"

            eligible_categories = [
                "Senior Citizen",
                "Person with Disability"
            ]

            duration = SPECIAL_DURATION

        for session_name in ["Morning", "Afternoon"]:

            opening_time, closing_time = SESSIONS[session_name]

            slots = generate_slots(
                opening_time,
                closing_time,
                duration
            )

            schedule_id = (
                f"{current_date.strftime('%Y%m%d')}_"
                f"{session_name.lower()}"
            )

            schedules.append({

                "schedule_id": schedule_id,
                "day": f"Day {day_number}",
                "date": current_date.strftime("%Y-%m-%d"),
                "category": category,
                "eligible_categories": eligible_categories,
                "session": session_name,
                "start_time": opening_time,
                "end_time": closing_time,
                "opening_time": opening_time,
                "closing_time": closing_time,
                "slot_duration": duration,
                "slots": slots,
                "total_slots": len(slots),
                "available_slots": len(slots),
                "status": "Published",
                "group_id": group_id,
                "created_at": datetime.now().isoformat()

            })

    schedules.sort(
        key=lambda x: (
            x["date"],
            session_order(x["session"])
        )
    )

    return schedules


# =========================================================
# SCHEDULE NOTIFICATION TRANSLATIONS
# =========================================================

def build_schedule_notification_translations(schedules):

    schedules = sorted(
        schedules,
        key=lambda x: (
            x["date"],
            session_order(x["session"])
        )
    )

    english_lines = []
    kannada_lines = []
    hindi_lines = []

    for schedule in schedules:

        day = schedule.get("day", "")

        schedule_date = datetime.strptime(
            schedule["date"], "%Y-%m-%d"
        ).strftime("%d %B %Y")

        session = schedule.get("session", "")
        start_time = schedule.get("start_time", "")
        end_time = schedule.get("end_time", "")
        category = schedule.get("category", "")

        if category == "General":
            en_category = "General"
            kn_category = "ಸಾಮಾನ್ಯ"
            hi_category = "सामान्य"
        else:
            en_category = "Senior Citizens and Persons with Disabilities"
            kn_category = "ಹಿರಿಯ ನಾಗರಿಕರು ಮತ್ತು ವಿಕಲಚೇತನರು"
            hi_category = "वरिष्ठ नागरिक और दिव्यांग व्यक्ति"

        if session == "Morning":
            en_session = "Morning"
            kn_session = "ಬೆಳಿಗ್ಗೆ"
            hi_session = "सुबह"
        else:
            en_session = "Afternoon"
            kn_session = "ಮಧ್ಯಾಹ್ನ"
            hi_session = "दोपहर"

        english_lines.append(
            f"{day}: {schedule_date} | {en_category} | "
            f"{en_session}: {start_time} - {end_time}"
        )

        kannada_lines.append(
            f"{day}: {schedule_date} | {kn_category} | "
            f"{kn_session}: {start_time} - {end_time}"
        )

        hindi_lines.append(
            f"{day}: {schedule_date} | {hi_category} | "
            f"{hi_session}: {start_time} - {end_time}"
        )

    return {
        "en": {
            "title": "New Ration Schedule Published",
            "message": (
                "A new ration distribution schedule has been published. "
                "Please check your eligible date and session before "
                "booking your token.\n\n"
                + "\n".join(english_lines)
            )
        },

        "kn": {
            "title": "ಹೊಸ ಪಡಿತರ ವೇಳಾಪಟ್ಟಿ ಪ್ರಕಟಿಸಲಾಗಿದೆ",
            "message": (
                "ಹೊಸ ಪಡಿತರ ವಿತರಣಾ ವೇಳಾಪಟ್ಟಿಯನ್ನು ಪ್ರಕಟಿಸಲಾಗಿದೆ. "
                "ಟೋಕನ್ ಬುಕ್ ಮಾಡುವ ಮೊದಲು ನಿಮಗೆ ಅನ್ವಯಿಸುವ ದಿನಾಂಕ "
                "ಮತ್ತು ಸಮಯವನ್ನು ಪರಿಶೀಲಿಸಿ.\n\n"
                + "\n".join(kannada_lines)
            )
        },

        "hi": {
            "title": "नई राशन वितरण समय-सारणी प्रकाशित",
            "message": (
                "नई राशन वितरण समय-सारणी प्रकाशित की गई है। "
                "टोकन बुक करने से पहले अपनी पात्र तारीख और समय "
                "जांच लें।\n\n"
                + "\n".join(hindi_lines)
            )
        }
    }


# =========================================================
# GET BENEFICIARY IDENTIFIER
# =========================================================

def get_beneficiary_notification_id(data, document_id):

    return str(
        data.get("bpl_number")
        or data.get("ration_card_number")
        or data.get("beneficiary_id")
        or data.get("id")
        or document_id
        or ""
    ).strip()


# =========================================================
# SEND SCHEDULE PUBLISHED NOTIFICATIONS
# =========================================================

def send_schedule_published_notifications(db, schedules):

    if not schedules:
        return 0

    beneficiaries = (
        db.collection(BENEFICIARY_COLLECTION)
        .where("shop_id", "==", SHOP_ID)
        .stream()
    )

    translations = build_schedule_notification_translations(
        schedules
    )

    group_id = schedules[0].get("group_id", "")

    notification_count = 0

    for beneficiary_doc in beneficiaries:

        beneficiary = beneficiary_doc.to_dict() or {}

        beneficiary_id = get_beneficiary_notification_id(
            beneficiary,
            beneficiary_doc.id
        )

        if not beneficiary_id:
            continue

        bpl_number = str(
            beneficiary.get("bpl_number") or ""
        ).strip()

        ration_card_number = str(
            beneficiary.get("ration_card_number") or ""
        ).strip()

        beneficiary_record_id = str(
            beneficiary.get("beneficiary_id") or ""
        ).strip()

        user_id = str(
            beneficiary.get("user_id") or beneficiary_id
        ).strip()

        notification_key = (
            f"{group_id}|{beneficiary_id}|Schedule Published"
        )

        notification_id = hashlib.sha256(
            notification_key.encode()
        ).hexdigest()

        notification_ref = (
            db.collection(NOTIFICATION_COLLECTION)
            .document(notification_id)
        )

        if notification_ref.get().exists:
            continue

        notification_data = {
            "shop_id": SHOP_ID,

            "beneficiary_id": beneficiary_id,
            "beneficiary_doc_id": beneficiary_doc.id,

            "bpl_number": bpl_number or beneficiary_id,
            "ration_card_number": ration_card_number,
            "beneficiary_record_id": beneficiary_record_id,

            "user_id": user_id,

            "category": "Schedule Published",
            "target_type": "individual",

            "title": translations["en"]["title"],
            "message": translations["en"]["message"],

            "translations": translations,

            "group_id": group_id,

            "is_read": False,

            "created_at": datetime.now()
        }

        notification_ref.set(notification_data)

        notification_count += 1

    return notification_count
# =========================================================
# LOAD PUBLISHED SCHEDULES
# =========================================================

def load_published_schedules(db):

    docs = (
        db.collection(SCHEDULE_COLLECTION)
        .where("status", "==", "Published")
        .stream()
    )

    schedules = []

    for doc in docs:

        data = doc.to_dict() or {}
        data["document_id"] = doc.id

        schedules.append(data)

    schedules.sort(
        key=lambda x: (
            x.get("date", ""),
            session_order(x.get("session", ""))
        )
    )

    return schedules


# =========================================================
# CHECK EXISTING SCHEDULE DATES
# =========================================================

def get_existing_schedule_dates(db):

    schedules = load_published_schedules(db)

    return {
        schedule.get("date")
        for schedule in schedules
        if schedule.get("date")
    }


# =========================================================
# PUBLISH THREE-DAY SCHEDULE
# =========================================================

def publish_three_day_schedule(db, start_date):

    schedules = build_three_day_schedules(start_date)

    existing_dates = get_existing_schedule_dates(db)

    new_dates = {
        schedule["date"]
        for schedule in schedules
    }

    overlapping_dates = new_dates.intersection(existing_dates)

    if overlapping_dates:
        return None, 0

    batch = db.batch()

    for schedule in schedules:

        doc_ref = (
            db.collection(SCHEDULE_COLLECTION)
            .document(schedule["schedule_id"])
        )

        batch.set(doc_ref, schedule)

    batch.commit()

    notification_count = send_schedule_published_notifications(
        db,
        schedules
    )

    return schedules, notification_count


# =========================================================
# GET BOOKINGS FOR A DATE
# =========================================================

def get_bookings_for_date(db, date_string):

    docs = (
        db.collection(BOOKING_COLLECTION)
        .where("date", "==", date_string)
        .stream()
    )

    return list(docs)


# =========================================================
# DELETE SCHEDULES FOR SELECTED DATE
# =========================================================

def delete_schedules_for_date(db, date_string):

    docs = list(
        db.collection(SCHEDULE_COLLECTION)
        .where("date", "==", date_string)
        .stream()
    )

    if not docs:
        return 0

    batch = db.batch()

    for doc in docs:
        batch.delete(doc.reference)

    batch.commit()

    return len(docs)


# =========================================================
# DISPLAY SCHEDULE DETAILS
# =========================================================

def display_schedule_details(schedule):

    session_name = schedule.get("session", "")

    if session_name == "Morning":
        session_icon = "🌅"
    else:
        session_icon = "🌇"

    st.markdown(
        f"""
        <div class="schedule-card">
            <h4>{session_icon} {session_name} Session</h4>
            <b>Category:</b> {schedule.get('category', '')}<br>
            <b>Time:</b>
            {schedule.get('start_time', '')} -
            {schedule.get('end_time', '')}<br>
            <b>Slot Duration:</b>
            {schedule.get('slot_duration', 0)} minutes<br>
            <b>Total Slots:</b>
            {schedule.get('total_slots', 0)}<br>
            <b>Available Slots:</b>
            {schedule.get('available_slots', 0)}
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.expander(f"View {session_name} Time Slots"):

        for slot in schedule.get("slots", []):

            st.write(
                f"🟢 {slot.get('label', '')} - "
                f"{slot.get('status', 'Available')}"
            )
# =========================================================
# PAGE 1 - DATE SELECTION
# =========================================================

def show_date_selection(db):

    st.markdown("""
    <div class="schedule-header">
        <h2>📅 Create Ration Schedule</h2>
        Select a starting date for the three-day distribution schedule.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="step-label">STEP 1 OF 3 - SELECT DATE</div>',
        unsafe_allow_html=True
    )

    selected_date = st.date_input(
        "Choose starting date",
        value=st.session_state.get(
            "schedule_start_date",
            date.today()
        ),
        min_value=date.today(),
        key="schedule_date_picker"
    )

    st.session_state["schedule_start_date"] = selected_date

    st.info(
        "Day 1 and Day 2: General beneficiaries (10-minute slots). "
        "Day 3: Senior citizens and persons with disabilities "
        "(15-minute slots)."
    )

    if st.button(
        "Next →",
        type="primary",
        use_container_width=True
    ):
        st.session_state["schedule_wizard_step"] = 2
        st.rerun()


# =========================================================
# PAGE 2 - REVIEW SCHEDULE
# =========================================================

def show_schedule_review(db):

    st.markdown("""
    <div class="schedule-header">
        <h2>📋 Review Schedule</h2>
        Check all dates and time slots before publishing.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="step-label">STEP 2 OF 3 - REVIEW SCHEDULE</div>',
        unsafe_allow_html=True
    )

    start_date = st.session_state.get(
        "schedule_start_date",
        date.today()
    )

    schedules = build_three_day_schedules(start_date)

    schedules.sort(
        key=lambda x: (
            x["date"],
            session_order(x["session"])
        )
    )

    for current_date in sorted(set(
        schedule["date"] for schedule in schedules
    )):

        date_schedules = [
            schedule for schedule in schedules
            if schedule["date"] == current_date
        ]

        date_schedules.sort(
            key=lambda x: session_order(x["session"])
        )

        st.subheader(
            f"📅 {datetime.strptime(current_date, '%Y-%m-%d').strftime('%d %B %Y')}"
        )

        for schedule in date_schedules:

            with st.expander(
                f"{'🌅' if schedule['session'] == 'Morning' else '🌇'} "
                f"{schedule['session']} Session - "
                f"{schedule['category']}",
                expanded=True
            ):
                display_schedule_details(schedule)

    # Check only the three dates being selected
    existing_schedules = load_published_schedules(db)

    new_dates = {
        schedule["date"] for schedule in schedules
    }

    existing_dates = {
        schedule.get("date")
        for schedule in existing_schedules
    }

    overlapping_dates = new_dates.intersection(existing_dates)

    if overlapping_dates:

        st.warning(
            "Schedules already exist for: "
            + ", ".join(sorted(overlapping_dates))
            + ". Please select different dates."
        )

    else:

        st.success(
            "These dates are available for publishing. "
            "Existing published schedules will be preserved."
        )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "← Previous",
            use_container_width=True
        ):
            st.session_state["schedule_wizard_step"] = 1
            st.rerun()

    with col2:

        if st.button(
            "🚀 Publish Schedule",
            type="primary",
            use_container_width=True,
            disabled=bool(overlapping_dates)
        ):

            published_schedules, notification_count = (
                publish_three_day_schedule(db, start_date)
            )

            if published_schedules is None:

                st.error(
                    "One or more selected dates already have "
                    "published schedules. Please choose different dates."
                )

            else:

                st.session_state["schedule_wizard_step"] = 3

                st.success("Schedule published successfully!")

                st.info(
                    f"Schedule notifications sent to "
                    f"{notification_count} beneficiaries."
                )

                st.rerun()


# =========================================================
# PAGE 3 - PUBLISHED SCHEDULES
# =========================================================

def show_published_page(db):

    st.markdown("""
    <div class="schedule-header">
        <h2>✅ Published Schedules</h2>
        View and manage every published date separately.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="step-label">STEP 3 OF 3 - MANAGE PUBLISHED DATES</div>',
        unsafe_allow_html=True
    )

    schedules = load_published_schedules(db)

    if not schedules:

        st.info("No published schedules available.")

    else:

        schedules_by_date = {}

        for schedule in schedules:

            schedule_date = schedule.get("date", "Unknown")

            schedules_by_date.setdefault(
                schedule_date, []
            ).append(schedule)

        st.success(
            f"{len(schedules_by_date)} published dates found."
        )

        for schedule_date in sorted(schedules_by_date.keys()):

            date_schedules = schedules_by_date[schedule_date]

            date_schedules.sort(
                key=lambda x: session_order(
                    x.get("session", "")
                )
            )

            st.divider()

            try:

                formatted_date = datetime.strptime(
                    schedule_date,
                    "%Y-%m-%d"
                ).strftime("%d %B %Y")

            except ValueError:

                formatted_date = schedule_date

            st.subheader(f"📅 {formatted_date}")

            for schedule in date_schedules:
                display_schedule_details(schedule)

            delete_key = (
                "delete_schedule_date_"
                + schedule_date.replace("-", "_")
            )

            confirm_key = (
                "confirm_schedule_date_"
                + schedule_date.replace("-", "_")
            )

            if st.button(
                f"🗑️ Delete {formatted_date}",
                key=delete_key,
                use_container_width=True
            ):

                st.session_state["pending_delete_date"] = schedule_date

            if st.session_state.get(
                "pending_delete_date"
            ) == schedule_date:

                st.warning(
                    f"Confirm deletion of both sessions for "
                    f"{formatted_date}?"
                )

                st.caption(
                    "Existing beneficiary bookings are protected. "
                    "Deletion will be blocked if bookings exist."
                )

                confirm = st.checkbox(
                    f"I confirm deletion of {formatted_date}",
                    key=confirm_key
                )

                if st.button(
                    "Confirm Delete",
                    key=f"confirm_{delete_key}",
                    type="primary",
                    disabled=not confirm,
                    use_container_width=True
                ):

                    bookings = get_bookings_for_date(
                        db,
                        schedule_date
                    )

                    if bookings:

                        st.error(
                            f"Cannot delete this date. "
                            f"{len(bookings)} booking(s) exist. "
                            "Beneficiary bookings are protected."
                        )

                    else:

                        deleted_count = delete_schedules_for_date(
                            db,
                            schedule_date
                        )

                        st.session_state.pop(
                            "pending_delete_date",
                            None
                        )

                        st.session_state.pop(
                            confirm_key,
                            None
                        )

                        st.success(
                            f"{formatted_date} deleted successfully. "
                            f"{deleted_count} schedule documents removed."
                        )

                        st.rerun()

                if st.button(
                    "Cancel",
                    key=f"cancel_{delete_key}",
                    use_container_width=True
                ):

                    st.session_state.pop(
                        "pending_delete_date",
                        None
                    )

                    st.session_state.pop(
                        confirm_key,
                        None
                    )

                    st.rerun()

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "← Back to Review",
            use_container_width=True
        ):

            st.session_state["schedule_wizard_step"] = 2
            st.session_state.pop("pending_delete_date", None)
            st.rerun()

    with col2:

        if st.button(
            "Create New Schedule",
            type="primary",
            use_container_width=True
        ):

            st.session_state["schedule_wizard_step"] = 1
            st.session_state.pop("pending_delete_date", None)
            st.rerun()


# =========================================================
# MAIN SCHEDULE MANAGEMENT
# =========================================================

def show_schedule_management():

    apply_schedule_styles()

    if not st.session_state.get("owner_logged_in"):

        st.warning("Please login as an owner first.")
        return

    db = initialize_firebase()

    if db is None:

        st.error("Unable to connect to Firebase.")
        return

    if "schedule_wizard_step" not in st.session_state:

        st.session_state["schedule_wizard_step"] = 1

    step = st.session_state["schedule_wizard_step"]

    if step == 1:

        show_date_selection(db)

    elif step == 2:

        show_schedule_review(db)

    elif step == 3:

        show_published_page(db)

    else:

        st.session_state["schedule_wizard_step"] = 1
        st.rerun()