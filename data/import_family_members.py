
from pathlib import Path
import sys

from openpyxl import load_workbook

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from utils.database import initialize_firebase


# ==========================================
# FILE CONFIGURATION
# ==========================================

EXCEL_FILE = (
    Path(__file__).resolve().parent
    / "SmartRation_Beneficiaries.xlsx"
)

COLLECTION = "beneficiaries"


# ==========================================
# CONNECT TO FIREBASE
# ==========================================

db = initialize_firebase()

if db is None:
    print("Firebase connection failed.")
    raise SystemExit(1)


# ==========================================
# READ EXCEL
# ==========================================

if not EXCEL_FILE.exists():
    print("Excel file not found:", EXCEL_FILE)
    raise SystemExit(1)

workbook = load_workbook(EXCEL_FILE, data_only=True)

if "Beneficiaries" not in workbook.sheetnames:
    print("Beneficiaries sheet not found.")
    raise SystemExit(1)

sheet = workbook["Beneficiaries"]

headers = [
    str(cell.value).strip()
    if cell.value is not None else ""
    for cell in sheet[1]
]

required_columns = [
    "beneficiary_id",
    "name",
    "bpl_number",
    "family_members",
    "category",
    "district",
    "village",
    "shop_id",
    "status",
    "registration_verified",
    "is_demo"
]

missing = [
    column for column in required_columns
    if column not in headers
]

if missing:
    print("Missing Excel columns:", missing)
    raise SystemExit(1)

column_index = {
    name: headers.index(name)
    for name in required_columns
}


# ==========================================
# LOAD FIRESTORE BENEFICIARIES
# ==========================================

collection = db.collection(COLLECTION)

documents = list(collection.stream())

updated = 0
added = 0
ambiguous = 0
invalid = 0
duplicate_rows = 0

processed_bpl = set()


# ==========================================
# IMPORT BENEFICIARIES
# ==========================================

for row in sheet.iter_rows(min_row=2, values_only=True):

    record = {}

    for column in required_columns:
        record[column] = row[column_index[column]]

    # Clean text fields
    for column in [
        "beneficiary_id",
        "name",
        "bpl_number",
        "category",
        "district",
        "village",
        "shop_id",
        "status"
    ]:
        record[column] = str(
            record[column] or ""
        ).strip()

    record["bpl_number"] = record["bpl_number"].upper()

    name = record["name"]
    bpl_number = record["bpl_number"]

    # Validate required fields
    if (
        not name
        or not bpl_number
        or not record["category"]
        or not record["village"]
        or not record["shop_id"]
    ):
        invalid += 1
        print("Skipped:", name, "- missing required information")
        continue

    # Validate family members
    try:
        family_members = int(record["family_members"])

        if family_members < 1:
            raise ValueError

    except (ValueError, TypeError):
        invalid += 1
        print("Skipped:", name, "- invalid family count")
        continue

    record["family_members"] = family_members

    # Prevent duplicate BPL numbers in Excel
    if bpl_number in processed_bpl:
        duplicate_rows += 1
        print("Duplicate Excel row skipped:", bpl_number)
        continue

    processed_bpl.add(bpl_number)

    # ======================================
    # MATCH EXISTING BENEFICIARY BY BPL
    # ======================================

    matches = []

    for document in documents:

        data = document.to_dict() or {}

        stored_bpl = str(
            data.get("bpl_number", "")
        ).strip().upper()

        if stored_bpl == bpl_number:
            matches.append(document)

    # ======================================
    # FALLBACK MATCH
    # ======================================

    if not matches:

        for document in documents:

            data = document.to_dict() or {}

            stored_name = str(
                data.get("name", "")
            ).strip()

            stored_category = str(
                data.get("category", "")
            ).strip()

            stored_village = str(
                data.get("village", "")
            ).strip()

            if (
                stored_name.casefold() == name.casefold()
                and stored_category.casefold() == record["category"].casefold()
                and stored_village.casefold() == record["village"].casefold()
            ):
                matches.append(document)

    # ======================================
    # EXISTING BENEFICIARY
    # UPDATE FAMILY MEMBERS ONLY
    # ======================================

    if len(matches) == 1:

        document_ref = matches[0].reference

        document_ref.update({
            "family_members": family_members
        })

        updated += 1

        print(
            "Updated:",
            name,
            "| BPL:",
            bpl_number,
            "| Family Members:",
            family_members
        )

        continue

    # ======================================
    # MULTIPLE MATCHES
    # ======================================

    if len(matches) > 1:

        ambiguous += 1
        print("Multiple matches - skipped:", name)
        continue

    # ======================================
    # NEW BENEFICIARY
    # ADD COMPLETE EXCEL DATA
    # ======================================

    new_data = {
        "beneficiary_id": record["beneficiary_id"],
        "name": name,
        "bpl_number": bpl_number,
        "family_members": family_members,
        "category": record["category"],
        "district": record["district"],
        "village": record["village"],
        "shop_id": record["shop_id"],
        "status": record["status"],
        "registration_verified": bool(
            record["registration_verified"]
        ),
        "is_demo": bool(record["is_demo"])
    }

    document_ref = collection.document()
    document_ref.set(new_data)

    # Keep local document list updated
    documents.append(document_ref.get())

    added += 1

    print(
        "Added NEW:",
        name,
        "| BPL:",
        bpl_number,
        "| Category:",
        record["category"],
        "| Family Members:",
        family_members
    )


# ==========================================
# FINAL REPORT
# ==========================================

print("\n===================================")
print("BENEFICIARY IMPORT COMPLETED")
print("===================================")

print("Existing beneficiaries updated :", updated)
print("New beneficiaries added         :", added)
print("Multiple matches                :", ambiguous)
print("Invalid / skipped               :", invalid)
print("Duplicate Excel rows            :", duplicate_rows)

print("===================================")
