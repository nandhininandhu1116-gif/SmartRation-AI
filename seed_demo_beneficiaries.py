
from datetime import datetime
from utils.database import initialize_firebase


# ==========================================
# SMART RATION AI - DEMO BENEFICIARY DATA
# ==========================================

beneficiaries = [
    ("Anitha Patil", "DEMO001", "General", "Doddaballapur", "SHOP001"),
    ("Meena Bhat", "DEMO002", "General", "Doddaballapur", "SHOP001"),
    ("Kavitha Gowda", "DEMO003", "General", "Doddaballapur", "SHOP001"),
    ("Ramesh Kumar", "DEMO004", "General", "Doddaballapur", "SHOP001"),
    ("Savitha Rao", "DEMO005", "General", "Doddaballapur", "SHOP001"),
    ("Manjunath", "DEMO006", "General", "Doddaballapur", "SHOP001"),
    ("Shobha Devi", "DEMO007", "General", "Doddaballapur", "SHOP001"),
    ("Prakash", "DEMO008", "General", "Doddaballapur", "SHOP001"),
    ("Geetha", "DEMO009", "General", "Doddaballapur", "SHOP001"),
    ("Suresh", "DEMO010", "General", "Doddaballapur", "SHOP001"),

    ("Deepa", "DEMO011", "General", "Nelamangala", "SHOP002"),
    ("Ravi", "DEMO012", "General", "Nelamangala", "SHOP002"),
    ("Pushpa", "DEMO013", "General", "Nelamangala", "SHOP002"),
    ("Harish", "DEMO014", "General", "Nelamangala", "SHOP002"),
    ("Shankar", "DEMO015", "General", "Nelamangala", "SHOP002"),
    ("Lakshmi", "DEMO016", "General", "Nelamangala", "SHOP002"),
    ("Sunil", "DEMO017", "General", "Nelamangala", "SHOP002"),
    ("Radha", "DEMO018", "General", "Nelamangala", "SHOP002"),
    ("Mahesh", "DEMO019", "General", "Nelamangala", "SHOP002"),
    ("Uma", "DEMO020", "General", "Nelamangala", "SHOP002"),

    ("Channamma", "DEMO021", "Senior Citizen", "Doddaballapur", "SHOP001"),
    ("Narayanappa", "DEMO022", "Senior Citizen", "Doddaballapur", "SHOP001"),
    ("Jayamma", "DEMO023", "Senior Citizen", "Nelamangala", "SHOP002"),
    ("Krishnappa", "DEMO024", "Senior Citizen", "Nelamangala", "SHOP002"),
    ("Parvathamma", "DEMO025", "Senior Citizen", "Doddaballapur", "SHOP001"),

    ("Anand", "DEMO026", "Person with Disability", "Doddaballapur", "SHOP001"),
    ("Suma", "DEMO027", "Person with Disability", "Doddaballapur", "SHOP001"),
    ("Mohan", "DEMO028", "Person with Disability", "Nelamangala", "SHOP002"),
    ("Rekha", "DEMO029", "Person with Disability", "Nelamangala", "SHOP002"),
    ("Krishna", "DEMO030", "Person with Disability", "Nelamangala", "SHOP002"),
]


def upload_demo_data():

    print("Connecting to Firebase...")

    db = initialize_firebase()

    if db is None:
        print("Firebase connection failed!")
        return

    collection = db.collection("beneficiaries")

    uploaded = 0
    skipped = 0

    print("\nUploading demo beneficiaries...\n")

    for name, bpl, category, village, shop_id in beneficiaries:

        doc_ref = collection.document(bpl)

        # Avoid overwriting existing records
        if doc_ref.get().exists:
            print(f"Already exists - {bpl}: {name}")
            skipped += 1
            continue

        data = {
            "beneficiary_id": bpl,
            "name": name,
            "bpl_number": bpl,
            "category": category,
            "district": "Bengaluru Rural",
            "village": village,
            "shop_id": shop_id,
            "status": "Active",
            "registration_verified": True,
            "is_demo": True,
            "created_at": datetime.now()
        }

        doc_ref.set(data)

        print(f"Uploaded: {name} ({bpl})")
        uploaded += 1

    print("\n================================")
    print("DEMO DATA UPLOAD COMPLETED")
    print("================================")
    print(f"Uploaded: {uploaded}")
    print(f"Already existed: {skipped}")
    print(f"Total records: {len(beneficiaries)}")


if __name__ == "__main__":
    upload_demo_data()
