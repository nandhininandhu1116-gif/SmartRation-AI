
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo


# ==========================================
# SMART RATION AI - DEMO BENEFICIARY DATA
# ==========================================

beneficiaries = [

    # 20 GENERAL BENEFICIARIES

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

    # 10 SENIOR CITIZENS

    ("Channamma", "DEMO021", "Senior Citizen", "Doddaballapur", "SHOP001"),
    ("Narayanappa", "DEMO022", "Senior Citizen", "Doddaballapur", "SHOP001"),
    ("Jayamma", "DEMO023", "Senior Citizen", "Nelamangala", "SHOP002"),
    ("Krishnappa", "DEMO024", "Senior Citizen", "Nelamangala", "SHOP002"),
    ("Parvathamma", "DEMO025", "Senior Citizen", "Doddaballapur", "SHOP001"),

    ("Basavarajappa", "DEMO031", "Senior Citizen", "Doddaballapur", "SHOP001"),
    ("Gangamma", "DEMO032", "Senior Citizen", "Nelamangala", "SHOP002"),
    ("Venkatesh", "DEMO033", "Senior Citizen", "Doddaballapur", "SHOP001"),
    ("Saraswathi", "DEMO034", "Senior Citizen", "Nelamangala", "SHOP002"),
    ("Nanjundappa", "DEMO035", "Senior Citizen", "Doddaballapur", "SHOP001"),

    # 10 PERSONS WITH DISABILITY

    ("Anand", "DEMO026", "Person with Disability", "Doddaballapur", "SHOP001"),
    ("Suma", "DEMO027", "Person with Disability", "Doddaballapur", "SHOP001"),
    ("Mohan", "DEMO028", "Person with Disability", "Nelamangala", "SHOP002"),
    ("Rekha", "DEMO029", "Person with Disability", "Nelamangala", "SHOP002"),
    ("Krishna", "DEMO030", "Person with Disability", "Nelamangala", "SHOP002"),

    ("Vijayalakshmi", "DEMO036", "Person with Disability", "Doddaballapur", "SHOP001"),
    ("Raghavendra", "DEMO037", "Person with Disability", "Nelamangala", "SHOP002"),
    ("Shilpa", "DEMO038", "Person with Disability", "Doddaballapur", "SHOP001"),
    ("Girish", "DEMO039", "Person with Disability", "Nelamangala", "SHOP002"),
    ("Manjula", "DEMO040", "Person with Disability", "Doddaballapur", "SHOP001"),
]


# ==========================================
# CREATE EXCEL WORKBOOK
# ==========================================

wb = Workbook()

ws = wb.active
ws.title = "Beneficiaries"

headers = [
    "beneficiary_id",
    "name",
    "bpl_number",
    "category",
    "district",
    "village",
    "shop_id",
    "status",
    "registration_verified",
    "is_demo"
]

ws.append(headers)


# ==========================================
# ADD BENEFICIARY RECORDS
# ==========================================

for name, bpl, category, village, shop_id in beneficiaries:

    row = [
        bpl,
        name,
        bpl,
        category,
        "Bengaluru Rural",
        village,
        shop_id,
        "Active",
        True,
        True
    ]

    ws.append(row)


# ==========================================
# FORMAT BENEFICIARY SHEET
# ==========================================

for cell in ws[1]:

    cell.font = Font(
        bold=True,
        color="FFFFFF",
        size=11
    )

    cell.fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )

    cell.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )


for row in ws.iter_rows(min_row=2):

    for cell in row:

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )


# ==========================================
# COLUMN WIDTH
# ==========================================

for column in ws.columns:

    max_length = 0

    column_letter = get_column_letter(
        column[0].column
    )

    for cell in column:

        if cell.value is not None:

            max_length = max(
                max_length,
                len(str(cell.value))
            )

    ws.column_dimensions[column_letter].width = max_length + 4


# ==========================================
# FILTER AND FREEZE HEADER
# ==========================================

ws.freeze_panes = "A2"

table = Table(
    displayName="BeneficiaryTable",
    ref=ws.dimensions
)

style = TableStyleInfo(
    name="TableStyleMedium2",
    showFirstColumn=False,
    showLastColumn=False,
    showRowStripes=True,
    showColumnStripes=False
)

table.tableStyleInfo = style

ws.add_table(table)


# ==========================================
# CREATE SUMMARY SHEET
# ==========================================

summary = wb.create_sheet("Summary")

summary.append([
    "Category",
    "Total Beneficiaries"
])

categories = [
    "General",
    "Senior Citizen",
    "Person with Disability"
]

for category in categories:

    count = sum(
        1
        for item in beneficiaries
        if item[2] == category
    )

    summary.append([
        category,
        count
    ])


summary.append([
    "TOTAL",
    len(beneficiaries)
])


# ==========================================
# FORMAT SUMMARY SHEET
# ==========================================

for cell in summary[1]:

    cell.font = Font(
        bold=True,
        color="FFFFFF",
        size=11
    )

    cell.fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )

    cell.alignment = Alignment(
        horizontal="center"
    )


for cell in summary[5]:

    cell.font = Font(
        bold=True,
        size=11
    )


summary.freeze_panes = "A2"

for column in summary.columns:

    letter = get_column_letter(
        column[0].column
    )

    max_length = max(
        len(str(cell.value or ""))
        for cell in column
    )

    summary.column_dimensions[letter].width = max_length + 5


# ==========================================
# SAVE EXCEL INSIDE DATA FOLDER
# ==========================================

output_folder = Path(__file__).resolve().parent

file_name = output_folder / "SmartRation_Beneficiaries.xlsx"

wb.save(file_name)


# ==========================================
# FINAL OUTPUT
# ==========================================

print("\n====================================")
print("SMART RATION AI DATASET CREATED")
print("====================================")

print("General Beneficiaries       : 20")
print("Senior Citizens             : 10")
print("Persons with Disability     : 10")

print("------------------------------------")
print("Total Beneficiaries         :", len(beneficiaries))
print("------------------------------------")

print("\nExcel File Saved Successfully!")
print("File Location:", file_name)

print("\n====================================")
