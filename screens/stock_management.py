
import streamlit as st
from datetime import datetime
from utils.database import initialize_firebase


# =====================================================
# CONFIGURATION
# =====================================================

STOCK_COLLECTION = "stock"
STOCK_DOCUMENT = "shop_inventory"

BENEFICIARY_COLLECTION = "beneficiaries"
NOTIFICATION_COLLECTION = "notifications"

LOW_STOCK_THRESHOLD = 20
DEFAULT_SHOP_ID = "SHOP001"

STOCK_ITEMS = {
    "Rice": "KG",
    "Ragi": "KG",
    "Wheat": "1 KG Packets",
    "Pulses / Dal": "1 KG Packets",
    "Soap": "Pieces",
    "Cooking Oil": "1 KG Packets"
}

DISPLAY_ORDER = list(STOCK_ITEMS.keys())


# =====================================================
# MULTILINGUAL ITEM NAMES
# =====================================================

ITEM_NAMES = {
    "en": {
        "Rice": "Rice",
        "Ragi": "Ragi",
        "Wheat": "Wheat",
        "Pulses / Dal": "Pulses / Dal",
        "Soap": "Soap",
        "Cooking Oil": "Cooking Oil"
    },
    "kn": {
        "Rice": "ಅಕ್ಕಿ",
        "Ragi": "ರಾಗಿ",
        "Wheat": "ಗೋಧಿ",
        "Pulses / Dal": "ಬೇಳೆ",
        "Soap": "ಸಾಬೂನು",
        "Cooking Oil": "ಅಡುಗೆ ಎಣ್ಣೆ"
    },
    "hi": {
        "Rice": "चावल",
        "Ragi": "रागी",
        "Wheat": "गेहूं",
        "Pulses / Dal": "दाल",
        "Soap": "साबुन",
        "Cooking Oil": "खाने का तेल"
    }
}


# =====================================================
# MULTILINGUAL UNITS
# =====================================================

UNITS = {
    "en": {
        "KG": "KG",
        "1 KG Packets": "1 KG Packets",
        "Pieces": "Pieces"
    },
    "kn": {
        "KG": "ಕೆ.ಜಿ.",
        "1 KG Packets": "1 ಕೆ.ಜಿ. ಪ್ಯಾಕೆಟ್‌ಗಳು",
        "Pieces": "ತುಣುಕುಗಳು"
    },
    "hi": {
        "KG": "किलो",
        "1 KG Packets": "1 किलो पैकेट",
        "Pieces": "पीस"
    }
}


# =====================================================
# STOCK UPDATE TRANSLATIONS
# =====================================================

STOCK_UPDATE_TRANSLATIONS = {
    "en": {
        "title": "Stock Updated - {item}",
        "message": (
            "{item} stock has been updated. "
            "Previous quantity: {previous_display}. "
            "Current availability: {current_display}."
        )
    },
    "kn": {
        "title": "ದಾಸ್ತಾನು ನವೀಕರಿಸಲಾಗಿದೆ - {item}",
        "message": (
            "{item} ದಾಸ್ತಾನು ನವೀಕರಿಸಲಾಗಿದೆ. "
            "ಹಿಂದಿನ ಪ್ರಮಾಣ: {previous_display}. "
            "ಪ್ರಸ್ತುತ ಲಭ್ಯತೆ: {current_display}."
        )
    },
    "hi": {
        "title": "स्टॉक अपडेट किया गया - {item}",
        "message": (
            "{item} का स्टॉक अपडेट किया गया है। "
            "पिछली मात्रा: {previous_display}। "
            "वर्तमान उपलब्धता: {current_display}।"
        )
    }
}


# =====================================================
# QUANTITY FORMATTING
# =====================================================

def format_quantity(quantity):

    try:
        quantity = float(quantity or 0)
    except (ValueError, TypeError):
        quantity = 0

    if quantity.is_integer():
        return str(int(quantity))

    return str(quantity)


def format_stock_display(item, quantity, language="en"):

    quantity_text = format_quantity(quantity)
    unit = STOCK_ITEMS.get(item, "KG")

    translated_unit = UNITS.get(
        language,
        UNITS["en"]
    ).get(unit, unit)

    if unit == "1 KG Packets":
        return f"{quantity_text} ({translated_unit})"

    return f"{quantity_text} {translated_unit}"


# =====================================================
# DESIGN
# =====================================================

def apply_stock_design():

    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #ffffff,
            #f4faf5,
            #e8f5e9
        );
    }

    section[data-testid="stSidebar"] {
        display: none;
    }

    .block-container {
        max-width: 1200px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .stock-header {
        background: linear-gradient(
            120deg,
            #064e3b,
            #15803d
        );
        padding: 28px;
        border-radius: 18px;
        color: white;
        margin-bottom: 25px;
    }

    .stock-header h1 {
        color: white;
        margin: 0;
    }

    .stock-header p {
        color: #dcfce7;
        margin-top: 8px;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: white;
        border: 1px solid #dcefe0;
        border-radius: 14px;
    }

    div.stFormSubmitButton > button {
        background: #15803d;
        color: white;
        border: none;
        border-radius: 9px;
        min-height: 45px;
        font-weight: 600;
    }

    div.stFormSubmitButton > button:hover {
        background: #166534;
        color: white;
    }

    </style>
    """, unsafe_allow_html=True)


# =====================================================
# FIREBASE
# =====================================================

def get_database():

    db = initialize_firebase()

    if db is None:
        raise ConnectionError("Firebase connection failed.")

    return db


def get_stock_document(db):

    doc = db.collection(
        STOCK_COLLECTION
    ).document(STOCK_DOCUMENT).get()

    if doc.exists:
        return doc.to_dict() or {}

    return {}


# =====================================================
# OWNER SHOP ID
# =====================================================

def get_owner_shop_id():

    shop_id = st.session_state.get("owner_shop_id")

    if shop_id:
        return str(shop_id).strip()

    owner = st.session_state.get("owner", {})

    if isinstance(owner, dict):

        shop_id = owner.get("shop_id")

        if shop_id:
            return str(shop_id).strip()

    return DEFAULT_SHOP_ID


# =====================================================
# STOCK STATUS
# =====================================================

def stock_monitoring_agent(stock):

    analysis = {}

    for item in DISPLAY_ORDER:

        try:
            quantity = float(stock.get(item, 0) or 0)
        except (ValueError, TypeError):
            quantity = 0

        if quantity <= 0:

            status = "Out of Stock"
            message = f"{item} is currently unavailable."

        elif quantity < LOW_STOCK_THRESHOLD:

            status = "Low Stock"
            message = (
                f"{item} stock is below 20 "
                f"{STOCK_ITEMS[item]}."
            )

        else:

            status = "Stock Available"
            message = f"{item} stock is sufficient."

        analysis[item] = {
            "quantity": quantity,
            "status": status,
            "message": message,
            "unit": STOCK_ITEMS[item]
        }

    return analysis


# =====================================================
# BENEFICIARY IDENTIFIERS
# =====================================================

def get_beneficiary_identifiers(data, document_id):

    beneficiary_id = (
        data.get("beneficiary_id")
        or data.get("id")
        or data.get("bpl_number")
        or data.get("ration_card_number")
        or document_id
    )

    bpl_number = (
        data.get("bpl_number")
        or data.get("ration_card_number")
        or data.get("bpl_no")
        or ""
    )

    ration_card_number = (
        data.get("ration_card_number")
        or data.get("bpl_number")
        or data.get("bpl_no")
        or ""
    )

    return {
        "beneficiary_id": str(beneficiary_id).strip(),
        "bpl_number": str(bpl_number).strip(),
        "ration_card_number": str(ration_card_number).strip(),
        "beneficiary_doc_id": str(document_id).strip()
    }


# =====================================================
# BENEFICIARIES LINKED TO SHOP
# =====================================================

def get_shop_beneficiaries(db, shop_id):

    if not shop_id:
        return []

    beneficiaries = db.collection(
        BENEFICIARY_COLLECTION
    ).where(
        "shop_id", "==", shop_id
    ).stream()

    eligible = []

    for doc in beneficiaries:

        data = doc.to_dict() or {}

        if data.get("registration_verified") is False:
            continue

        if data.get("status") and str(
            data.get("status")
        ).strip().lower() not in ["active", "verified"]:
            continue

        if data.get("is_active") is False:
            continue

        identifiers = get_beneficiary_identifiers(
            data,
            doc.id
        )

        eligible.append({
            **identifiers,
            "data": data
        })

    return eligible


# =====================================================
# BUILD MULTILINGUAL NOTIFICATION
# =====================================================

def build_stock_notification(
    item,
    quantity,
    previous_quantity
):

    translated = {}

    for language in ["en", "kn", "hi"]:

        item_name = ITEM_NAMES[language][item]

        previous_display = format_stock_display(
            item,
            previous_quantity,
            language
        )

        current_display = format_stock_display(
            item,
            quantity,
            language
        )

        translated[language] = {

            "title": STOCK_UPDATE_TRANSLATIONS[
                language
            ]["title"].format(
                item=item_name
            ),

            "message": STOCK_UPDATE_TRANSLATIONS[
                language
            ]["message"].format(
                item=item_name,
                previous_display=previous_display,
                current_display=current_display
            )
        }

    return translated


# =====================================================
# CREATE NOTIFICATION FOR BENEFICIARY
# =====================================================

def create_stock_notification(
    db,
    beneficiary,
    shop_id,
    item,
    quantity,
    previous_quantity,
    status
):

    translations = build_stock_notification(
        item,
        quantity,
        previous_quantity
    )

    notification_data = {

        "title": translations["en"]["title"],

        "message": translations["en"]["message"],

        "translations": translations,

        "category": "Stock Updated",

        "target_type": "individual",

        "shop_id": shop_id,

        "beneficiary_id": beneficiary["beneficiary_id"],

        "user_id": beneficiary["beneficiary_id"],

        "bpl_number": beneficiary["bpl_number"],

        "ration_card_number": beneficiary["ration_card_number"],

        "beneficiary_doc_id": beneficiary["beneficiary_doc_id"],

        "beneficiary_document_id": beneficiary["beneficiary_doc_id"],

        "item": item,

        "previous_quantity": previous_quantity,

        "new_quantity": quantity,

        "quantity": quantity,

        "unit": STOCK_ITEMS[item],

        "status": status,

        "is_read": False,

        "created_at": datetime.now()
    }

    db.collection(
        NOTIFICATION_COLLECTION
    ).add(notification_data)


# =====================================================
# PROCESS AUTOMATIC STOCK NOTIFICATIONS
# =====================================================

def process_stock_notifications(
    db,
    updated_stock,
    previous_stock
):

    shop_id = get_owner_shop_id()

    if not shop_id:

        return {
            "error": "Owner Shop ID was not found.",
            "notifications_sent": 0
        }

    beneficiaries = get_shop_beneficiaries(
        db,
        shop_id
    )

    analysis = stock_monitoring_agent(
        updated_stock
    )

    notifications_sent = 0
    changed_items = []
    notification_errors = []

    for item in DISPLAY_ORDER:

        try:

            new_quantity = float(
                updated_stock.get(item, 0) or 0
            )

            old_quantity = float(
                previous_stock.get(item, 0) or 0
            )

        except (ValueError, TypeError):

            continue

        if new_quantity == old_quantity:
            continue

        changed_items.append(item)

        status = analysis[item]["status"]

        for beneficiary in beneficiaries:

            try:

                create_stock_notification(
                    db=db,
                    beneficiary=beneficiary,
                    shop_id=shop_id,
                    item=item,
                    quantity=new_quantity,
                    previous_quantity=old_quantity,
                    status=status
                )

                notifications_sent += 1

            except Exception as error:

                notification_errors.append(
                    f"{beneficiary['beneficiary_id']}: {error}"
                )

    return {
        "error": None,
        "notifications_sent": notifications_sent,
        "changed_items": changed_items,
        "beneficiaries_count": len(beneficiaries),
        "notification_errors": notification_errors
    }


# =====================================================
# SAVE STOCK
# =====================================================

def save_stock(db, stock):

    stock_ref = db.collection(
        STOCK_COLLECTION
    ).document(STOCK_DOCUMENT)

    existing_doc = stock_ref.get()

    existing_data = (
        existing_doc.to_dict()
        if existing_doc.exists
        else {}
    ) or {}

    previous_stock = existing_data.get(
        "total_stock",
        {}
    ) or {}

    stock_ref.set(
        {
            "total_stock": stock,
            "stock_units": STOCK_ITEMS,
            "updated_at": datetime.now()
        },
        merge=True
    )

    return process_stock_notifications(
        db,
        stock,
        previous_stock
    )


# =====================================================
# STOCK STATUS DISPLAY
# =====================================================

def show_stock_agent(stock):

    analysis = stock_monitoring_agent(stock)

    st.subheader("Stock Status")

    st.caption(
        "Stock availability is checked automatically. "
        "Low stock threshold: Below 20 units."
    )

    low_items = []
    out_items = []
    available_items = []

    for item, details in analysis.items():

        if details["status"] == "Out of Stock":
            out_items.append(item)

        elif details["status"] == "Low Stock":
            low_items.append(item)

        else:
            available_items.append(item)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Stock Available",
        len(available_items)
    )

    col2.metric(
        "Low Stock",
        len(low_items)
    )

    col3.metric(
        "Out of Stock",
        len(out_items)
    )

    if out_items:
        st.error(
            "Out of Stock: " + ", ".join(out_items)
        )

    if low_items:
        st.warning(
            "Low Stock Alert: " + ", ".join(low_items)
        )

    if not low_items and not out_items:
        st.success(
            "All stock items are sufficient."
        )

    with st.expander("View Stock Status for All Items"):

        for item, details in analysis.items():

            quantity = details["quantity"]
            status = details["status"]

            quantity_display = format_stock_display(
                item,
                quantity
            )

            if status == "Out of Stock":

                st.error(
                    f"{item}: {quantity_display} - Out of Stock"
                )

            elif status == "Low Stock":

                st.warning(
                    f"{item}: {quantity_display} - Low Stock"
                )

            else:

                st.success(
                    f"{item}: {quantity_display} - Stock Available"
                )

    return analysis


# =====================================================
# PAGE 1: OWNER STOCK ENTRY
# =====================================================

def show_stock_entry(db):

    st.markdown("""
    <div class="stock-header">
        <h1>Stock Management</h1>
        <p>Manage and update ration shop inventory</p>
    </div>
    """, unsafe_allow_html=True)

    existing_data = get_stock_document(db)

    existing_stock = existing_data.get(
        "total_stock",
        {}
    ) or {}

    st.divider()

    st.subheader("Update Stock")

    st.caption(
        "Previously saved quantities are shown below. "
        "Edit only the items whose stock has changed."
    )

    form_version = st.session_state.get(
        "stock_form_version",
        0
    )

    with st.form(
        key=f"owner_stock_form_{form_version}"
    ):

        entered_values = {}

        for item in DISPLAY_ORDER:

            try:

                saved_quantity = float(
                    existing_stock.get(item, 0) or 0
                )

            except (ValueError, TypeError):

                saved_quantity = 0

            if STOCK_ITEMS[item] != "KG":
                saved_quantity = int(saved_quantity)

            st.markdown(f"**{item}**")

            entered_values[item] = st.text_input(
                f"Quantity ({STOCK_ITEMS[item]})",
                value=str(saved_quantity),
                key=f"stock_entry_{item}_{form_version}"
            )

        submitted = st.form_submit_button(
            "Save & Update Stock",
            use_container_width=True
        )

        if submitted:

            updated_stock = {}

            try:

                for item in DISPLAY_ORDER:

                    try:

                        updated_stock[item] = float(
                            existing_stock.get(item, 0) or 0
                        )

                    except (ValueError, TypeError):

                        updated_stock[item] = 0

                for item, value in entered_values.items():

                    if value.strip() == "":
                        continue

                    quantity = float(value.strip())

                    if quantity < 0:

                        raise ValueError(
                            f"{item} quantity cannot be negative."
                        )

                    if STOCK_ITEMS[item] != "KG":

                        if not quantity.is_integer():

                            raise ValueError(
                                f"{item} quantity must be a whole number."
                            )

                        quantity = int(quantity)

                    updated_stock[item] = quantity

                result = save_stock(
                    db,
                    updated_stock
                )

                if result and result.get("error"):

                    st.warning(
                        result["error"]
                    )

                else:

                    st.session_state[
                        "stock_notification_result"
                    ] = {
                        "sent_count": result.get(
                            "notifications_sent", 0
                        ),
                        "changed_items": result.get(
                            "changed_items", []
                        ),
                        "beneficiaries_count": result.get(
                            "beneficiaries_count", 0
                        ),
                        "notification_errors": result.get(
                            "notification_errors", []
                        )
                    }

                st.session_state[
                    "owner_stock_page"
                ] = "updated"

                st.session_state[
                    "stock_form_version"
                ] = form_version + 1

                st.rerun()

            except ValueError as e:

                st.error(str(e))

            except Exception as e:

                st.error(
                    f"Unable to save stock: {e}"
                )


# =====================================================
# PAGE 2: UPDATED STOCK
# =====================================================

def show_updated_stock(db):

    st.markdown("""
    <div class="stock-header">
        <h1>Stock Updated Successfully</h1>
        <p>Your ration shop inventory has been saved</p>
    </div>
    """, unsafe_allow_html=True)

    try:

        data = get_stock_document(db)

        stock = data.get(
            "total_stock",
            {}
        ) or {}

    except Exception as e:

        st.error(
            f"Unable to load stock: {e}"
        )

        return

    st.success(
        "All stock quantities saved successfully!"
    )

    notification_result = st.session_state.get(
        "stock_notification_result",
        {}
    )

    changed_items = notification_result.get(
        "changed_items",
        []
    )

    sent_count = notification_result.get(
        "sent_count",
        0
    )

    beneficiaries_count = notification_result.get(
        "beneficiaries_count",
        0
    )

    notification_errors = notification_result.get(
        "notification_errors",
        []
    )

    if changed_items:

        st.info(
            "Stock changed: " + ", ".join(changed_items)
        )

        st.success(
            f"{sent_count} stock update notifications created "
            f"for {beneficiaries_count} beneficiaries."
        )

        if notification_errors:

            st.warning(
                f"{len(notification_errors)} notification(s) "
                "could not be created."
            )

    else:

        st.info(
            "No stock quantities changed. "
            "No notifications were sent."
        )

    show_stock_agent(stock)

    st.divider()

    st.subheader("Updated Stock Details")

    columns = st.columns(2)

    for index, item in enumerate(DISPLAY_ORDER):

        try:

            quantity = float(
                stock.get(item, 0) or 0
            )

        except (ValueError, TypeError):

            quantity = 0

        quantity_display = format_stock_display(
            item,
            quantity
        )

        with columns[index % 2]:

            with st.container(border=True):

                st.markdown(f"**{item}**")

                st.markdown(
                    f"<h2 style='color:#15803d'>{quantity_display}</h2>",
                    unsafe_allow_html=True
                )

                if quantity <= 0:
                    st.error("Out of Stock")

                elif quantity < LOW_STOCK_THRESHOLD:
                    st.warning("Low Stock")

                else:
                    st.success("Stock Available")

    st.divider()

    st.caption(
        f"Last updated: {data.get('updated_at', 'Not available')}"
    )

    if st.button(
        "Back to Update Stock",
        use_container_width=True
    ):

        st.session_state[
            "owner_stock_page"
        ] = "entry"

        st.rerun()


# =====================================================
# MAIN FUNCTION
# =====================================================

def show_stock_management():

    apply_stock_design()

    try:

        db = get_database()

    except Exception as e:

        st.error(str(e))

        return

    current_page = st.session_state.get(
        "owner_stock_page",
        "entry"
    )

    if current_page == "updated":

        show_updated_stock(db)

    else:

        show_stock_entry(db)
