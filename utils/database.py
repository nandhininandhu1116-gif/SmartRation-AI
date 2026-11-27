
import firebase_admin
from firebase_admin import credentials, firestore
import streamlit as st
from pathlib import Path


# ==========================================
# FIREBASE INITIALIZATION
# ==========================================

def initialize_firebase():

    try:

        # Reuse existing Firebase connection

        if not firebase_admin._apps:

            key_path = (
                Path(__file__).resolve().parent.parent
                / "secrets"
                / "firebase-admin-key.json"
            )

            if not key_path.exists():

                st.error(
                    "Firebase service account key was not found."
                )

                return None

            credential = credentials.Certificate(
                str(key_path)
            )

            firebase_admin.initialize_app(
                credential
            )

        return firestore.client()

    except Exception as e:

        st.error(
            f"Could not connect to Firebase: {e}"
        )

        return None


# ==========================================
# REGISTER VERIFIED BENEFICIARY
# ==========================================

def register_beneficiary(beneficiary_data):

    db = initialize_firebase()

    if db is None:
        return False, "Firebase connection failed."

    try:

        if not isinstance(beneficiary_data, dict):
            return False, "Invalid beneficiary information."

        # Read beneficiary details

        name = str(
            beneficiary_data.get("name", "")
        ).strip()

        bpl_number = str(
            beneficiary_data.get("bpl_number", "")
        ).strip().upper()

        category = str(
            beneficiary_data.get("category", "")
        ).strip()

        village = str(
            beneficiary_data.get("village", "")
        ).strip()

        # Validate required fields

        if not name or not bpl_number:
            return False, "Name and ration card number are required."

        if not category:
            return False, "Please select a beneficiary category."

        if not village:
            return False, "Please enter the village."

        # Allowed beneficiary categories

        allowed_categories = [
            "General",
            "Senior Citizen",
            "Person with Disability"
        ]

        if category not in allowed_categories:

            return False, "Invalid beneficiary category."

        beneficiaries = db.collection(
            "beneficiaries"
        )

        # Check duplicate ration card number

        existing = (
            beneficiaries
            .where("bpl_number", "==", bpl_number)
            .limit(1)
            .stream()
        )

        if next(existing, None):

            return False, (
                "This ration card is already registered."
            )

        # Prepare beneficiary record

        beneficiary_record = {

            "name": name,

            "bpl_number": bpl_number,

            "category": category,

            "village": village,

            "status": "Active",

            "registration_verified": True,

            "is_demo": False,

            "created_at": firestore.SERVER_TIMESTAMP
        }

        # Preserve optional shop_id if supplied.
        # Shop validation will be added when the
        # multi-shop Firestore structure is implemented.

        shop_id = beneficiary_data.get("shop_id")

        if shop_id:
            beneficiary_record["shop_id"] = str(
                shop_id
            ).strip()

        # Save beneficiary

        beneficiaries.add(
            beneficiary_record
        )

        return True, "Beneficiary registered successfully."

    except Exception as e:

        return False, f"Registration failed: {e}"


# ==========================================
# GET BENEFICIARY USING LOGIN DETAILS
# ==========================================

def get_beneficiary_by_credentials(
    name,
    bpl_number
):

    db = initialize_firebase()

    if db is None:
        return None

    try:

        name = str(name or "").strip()

        bpl_number = str(
            bpl_number or ""
        ).strip().upper()

        if not name or not bpl_number:
            return None

        # Search using ration card number

        results = (
            db.collection("beneficiaries")
            .where("bpl_number", "==", bpl_number)
            .limit(1)
            .stream()
        )

        for document in results:

            beneficiary = document.to_dict() or {}

            stored_name = str(
                beneficiary.get("name", "")
            ).strip()

            # Validate beneficiary details

            if (
                stored_name.casefold() == name.casefold()
                and beneficiary.get("status") == "Active"
                and beneficiary.get("registration_verified") is True
            ):

                beneficiary["document_id"] = document.id

                return beneficiary

        return None

    except Exception as e:

        st.error(
            f"Beneficiary lookup failed: {e}"
        )

        return None


# ==========================================
# GET BENEFICIARY BY RATION CARD NUMBER
# ==========================================

def get_beneficiary_by_bpl(bpl_number):

    db = initialize_firebase()

    if db is None:
        return None

    try:

        bpl_number = str(
            bpl_number or ""
        ).strip().upper()

        if not bpl_number:
            return None

        results = (
            db.collection("beneficiaries")
            .where("bpl_number", "==", bpl_number)
            .limit(1)
            .stream()
        )

        for document in results:

            beneficiary = document.to_dict() or {}

            beneficiary["document_id"] = document.id

            return beneficiary

        return None

    except Exception as e:

        st.error(
            f"Beneficiary lookup failed: {e}"
        )

        return None
