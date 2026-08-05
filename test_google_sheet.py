import gspread
from google.oauth2.service_account import Credentials

# -----------------------------
# Google API permissions
# -----------------------------
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets.readonly",
    "https://www.googleapis.com/auth/drive.readonly"
]

# -----------------------------
# Authenticate using your JSON key
# -----------------------------
creds = Credentials.from_service_account_file(
    "pbie-prompt-generator-511f6bcfb9ab.json",
    scopes=SCOPES
)

client = gspread.authorize(creds)

# -----------------------------
# Open your Google Sheet
# -----------------------------
sheet = client.open("PBIE Requests").sheet1

# -----------------------------
# Read all rows
# -----------------------------
rows = sheet.get_all_records()

print(f"Found {len(rows)} response(s).\n")

# Print each response
for i, row in enumerate(rows, start=1):
    print(f"Response {i}")
    print("-" * 40)
    for key, value in row.items():
        print(f"{key}: {value}")
    print()