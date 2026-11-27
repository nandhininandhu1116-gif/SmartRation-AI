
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

STOCK_ITEMS = {
    "Rice": "KG",
    "Ragi": "KG",
    "Wheat": "KG",
    "Pulses / Dal": "1 KG Packets",
    "Soap": "Pieces",
    "Cooking Oil": "1 KG Packets"
}

DISPLAY_ORDER = list(STOCK_ITEMS.keys())


# =====================================================
# MULTILINGUAL STOCK ALERTS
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
        "Cooking Oil": "खाना पकाने का तेल"
    }
}


UNITS = {
    "en": {
        "KG": "KG",
        "1 KG Packets": "1 KG packets",
        "Pieces": "pieces"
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


ALERT_TRANSLATIONS = {
    "en": {
        "low_title": "Low Stock Alert - {item}",
        "low_message": (
            "{item} stock is running low. "
            "Current availability: {quantity} {unit}. "
            "Please check availability before visiting the ration shop."
        ),
        "out_title": "Out of Stock Alert - {item}",
        "out_message": (
            "{item} is currently unavailable at your ration shop. "
            "Please check the latest stock updates before visiting."
        )
    },

    "kn": {
        "low_title": "ಕಡಿಮೆ ದಾಸ್ತಾನು ಎಚ್ಚರಿಕೆ - {item}",
        "low_message": (
            "{item} ದಾಸ್ತಾನು ಕಡಿಮೆಯಾಗಿದೆ. "
            "ಪ್ರಸ್ತುತ ಲಭ್ಯತೆ: {quantity} {unit}. "
            "ಪಡಿತರ ಅಂಗಡಿಗೆ ಭೇಟಿ ನೀಡುವ ಮೊದಲು ಲಭ್ಯತೆಯನ್ನು ಪರಿಶೀಲಿಸಿ."
        ),
        "out_title": "ದಾಸ್ತಾನು ಲಭ್ಯವಿಲ್ಲ - {item}",
        "out_message": (
            "ನಿಮ್ಮ ಪಡಿತರ ಅಂಗಡಿಯಲ್ಲಿ ಪ್ರಸ್ತುತ {item} ಲಭ್ಯವಿಲ್ಲ. "
            "ಭೇಟಿ ನೀಡುವ ಮೊದಲು ಇತ್ತೀಚಿನ ದಾಸ್ತಾನು ಮಾಹಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ."
        )
    },

    "hi": {
        "low_title": "कम स्टॉक चेतावनी - {item}",
        "low_message": (
            "{item} का स्टॉक कम हो रहा है। "
            "वर्तमान उपलब्धता: {quantity} {unit}. "
            "राशन दुकान जाने से पहले उपलब्धता जांच लें।"
        ),
        "out_title": "स्टॉक उपलब्ध नहीं - {item}",
        "out_message": (
            "आपकी राशन दुकान पर फिलहाल {item} उपलब्ध नहीं है। "
            "जाने से पहले नवीनतम स्टॉक जानकारी जांच लें।"
        )
    }
}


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

    return None


# =====================================================
# AI STOCK MONITORING AGENT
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
            message = f"{item} stock is below 20 {STOCK_ITEMS[item]}."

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

        eligible.append({
            "beneficiary_id": doc.id,
            "data": data
        })

    return eligible


# =====================================================
# BUILD THREE-LANGUAGE NOTIFICATION
# =====================================================

def build_stock_notification(item, quantity, status):

    translated = {}

    for language in ["en", "kn", "hi"]:

        item_name = ITEM_NAMES[language][item]
        unit = UNITS[language][STOCK_ITEMS[item]]

        if status == "Out of Stock":

            title = ALERT_TRANSLATIONS[language]["out_title"]
            message = ALERT_TRANSLATIONS[language]["out_message"]

        else:

            title = ALERT_TRANSLATIONS[language]["low_title"]
            message = ALERT_TRANSLATIONS[language]["low_message"]

        translated[language] = {
            "title": title.format(item=item_name),
            "message": message.format(
                item=item_name,
                quantity=quantity,
                unit=unit
            )
        }

    return translated


# =====================================================
# CREATE NOTIFICATION FOR A BENEFICIARY
# =====================================================

def create_stock_notification(
    db,
    beneficiary,
    shop_id,
    item,
    quantity,
    status
):

    beneficiary_data = beneficiary["data"]
    beneficiary_id = beneficiary["beneficiary_id"]

    translations = build_stock_notification(
        item,
        quantity,
        status
    )

    # English remains the default.
    notification_data = {
        "title": translations["en"]["title"],
        "message": translations["en"]["message"],

        # All language versions are stored.
        "translations": translations,

        # Beneficiary dashboard matching fields.
        "category": "Announcement",
        "target_type": "shop",
        "shop_id": shop_id,

        "beneficiary_id": beneficiary_id,
        "user_id": beneficiary_id,
        "bpl_number": beneficiary_data.get("bpl_number", ""),

        "item": item,
        "quantity": quantity,
        "unit": STOCK_ITEMS[item],
        "status": status,

        "is_read": False,
        "created_at": datetime.now().isoformat()
    }

    db.collection(
        NOTIFICATION_COLLECTION
    ).add(notification_data)


# =====================================================
# PROCESS STOCK NOTIFICATIONS
# =====================================================

def process_stock_notifications(db, updated_stock):

    shop_id = get_owner_shop_id()

    if not shop_id:
        return {
            "error": "Owner Shop ID was not found."
        }

    stock_ref = db.collection(
        STOCK_COLLECTION
    ).document(STOCK_DOCUMENT)

    stock_doc = stock_ref.get()

    existing_data = (
        stock_doc.to_dict() if stock_doc.exists else {}
    ) or {}

    previous_alert_state = existing_data.get(
        "stock_alert_state", {}
    ) or {}

    new_alert_state = dict(previous_alert_state)

    beneficiaries = get_shop_beneficiaries(
        db,
        shop_id
    )

    analysis = stock_monitoring_agent(updated_stock)

    for item, details in analysis.items():

        quantity = details["quantity"]
        status = details["status"]

        previous = previous_alert_state.get(item, {})

        previous_status = previous.get("status")
        previous_quantity = previous.get("quantity")

        # Sufficient stock resets the alert state.
        if status == "Stock Available":

            new_alert_state[item] = {
                "status": status,
                "quantity": quantity
            }

            continue

        # Do not send duplicate notifications
        # if status and quantity are unchanged.
        if (
            previous_status == status
            and previous_quantity == quantity
        ):
            continue

        for beneficiary in beneficiaries:

            create_stock_notification(
                db,
                beneficiary,
                shop_id,
                item,
                quantity,
                status
            )

        new_alert_state[item] = {
            "status": status,
            "quantity": quantity
        }

    stock_ref.set(
        {
            "stock_alert_state": new_alert_state
        },
        merge=True
    )

    return {"error": None}


# =====================================================
# SAVE STOCK
# =====================================================

def save_stock(db, stock):

    db.collection(
        STOCK_COLLECTION
    ).document(STOCK_DOCUMENT).set(
        {
            "total_stock": stock,
            "stock_units": STOCK_ITEMS,
            "updated_at": datetime.now().isoformat()
        },
        merge=True
    )

    return process_stock_notifications(
        db,
        stock
    )


# =====================================================
# AI AGENT DISPLAY
# =====================================================

def show_stock_agent(stock):

    analysis = stock_monitoring_agent(stock)

    st.subheader("AI Stock Monitoring Agent")

    st.caption(
        "Automatically analyses all ration items. "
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

    col1.metric("Stock Available", len(available_items))
    col2.metric("Low Stock", len(low_items))
    col3.metric("Out of Stock", len(out_items))

    if out_items:
        st.error("Out of Stock: " + ", ".join(out_items))

    if low_items:
        st.warning("Low Stock Alert: " + ", ".join(low_items))

    if not low_items and not out_items:
        st.success(
            "AI Agent Analysis: All stock items are sufficient."
        )

    with st.expander("View Agent Analysis for All Items"):

        for item, details in analysis.items():

            quantity = details["quantity"]
            unit = details["unit"]
            status = details["status"]

            if status == "Out of Stock":
                st.error(f"{item}: {quantity} {unit} - Out of Stock")

            elif status == "Low Stock":
                st.warning(f"{item}: {quantity} {unit} - Low Stock")

            else:
                st.success(f"{item}: {quantity} {unit} - Stock Available")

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
        "total_stock", {}
    ) or {}

    st.divider()

    st.subheader("Update Stock")

    st.caption(
        "Previously saved quantities are shown below. "
        "Edit only the items whose stock has changed."
    )

    form_version = st.session_state.get(
        "stock_form_version", 0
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

                result = save_stock(db, updated_stock)

                if result and result.get("error"):
                    st.warning(result["error"])

                st.session_state["owner_stock_page"] = "updated"

                st.session_state["stock_form_version"] = (
                    form_version + 1
                )

                st.rerun()

            except ValueError as e:
                st.error(str(e))

            except Exception as e:
                st.error(f"Unable to save stock: {e}")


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
            "total_stock", {}
        ) or {}

    except Exception as e:

        st.error(f"Unable to load stock: {e}")
        return

    st.success("All stock quantities saved successfully!")

    # AI agent appears only after stock update.
    show_stock_agent(stock)

    st.divider()

    st.subheader("Updated Stock Details")

    columns = st.columns(2)

    for index, item in enumerate(DISPLAY_ORDER):

        try:
            quantity = float(stock.get(item, 0) or 0)
        except (ValueError, TypeError):
            quantity = 0

        if quantity.is_integer():
            quantity = int(quantity)

        with columns[index % 2]:

            with st.container(border=True):

                st.markdown(f"**{item}**")

                st.markdown(
                    f"<h2 style='color:#15803d'>{quantity}</h2>",
                    unsafe_allow_html=True
                )

                st.caption(STOCK_ITEMS[item])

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

        st.session_state["owner_stock_page"] = "entry"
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
        "owner_stock_page", "entry"
    )

    if current_page == "updated":
        show_updated_stock(db)

    else:
        show_stock_entry(db)
