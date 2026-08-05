import pandas as pd
import gspread
from google.oauth2.service_account import Credentials

# -----------------------------
# Connect to Google Sheet
# -----------------------------

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets.readonly",
    "https://www.googleapis.com/auth/drive.readonly"
]

creds = Credentials.from_service_account_file(
    "pbie-prompt-generator-511f6bcfb9ab.json",
    scopes=SCOPES
)

client = gspread.authorize(creds)

sheet = client.open("PBIE Requests").sheet1

responses = sheet.get_all_records()

# Select the first response
row = responses[0]


# -----------------------------
# Extract values from response
# -----------------------------

book_url = row.get("Book URL", "")
analysis_purpose = row.get("Analysis Purpose", "")
business_objective = row.get("Business Objective", "")
report_audience = row.get("Who is the report for?", "")

internal_insights = row.get(
    "Are there any internal insights PBIE should consider?\n\nExamples:\n- Sales have declined over the past six months.\n- Readers requested more hands-on labs.\n- We plan to launch a second edition next year.",
    ""
)

priority_areas = row.get(
    "Which areas should PBIE emphasize?\n\nPBIE will still perform the complete analysis; these selections only increase the depth of these sections.",
    ""
)

analysis_depth = row.get("Analysis Depth", "")
additional_notes = row.get("Additional Notes", "")


# -----------------------------
# Handle empty responses
# -----------------------------

def clean(value):
    if value is None or pd.isna(value) or str(value).strip() == "":
        return "NO USER INPUT PROVIDED"
    return str(value)


# -----------------------------
# Read PBIE template
# -----------------------------

with open("pbie_template.md", "r", encoding="utf-8") as file:
    template = file.read()


# -----------------------------
# Replace placeholders
# -----------------------------

replacements = {
    "{{BOOK_URL}}": clean(book_url),
    "{{ANALYSIS_PURPOSE}}": clean(analysis_purpose),
    "{{BUSINESS_OBJECTIVE}}": clean(business_objective),
    "{{REPORT_AUDIENCE}}": clean(report_audience),
    "{{INTERNAL_INSIGHTS}}": clean(internal_insights),
    "{{PRIORITY_AREAS}}": clean(priority_areas),
    "{{ANALYSIS_DEPTH}}": clean(analysis_depth),
    "{{ADDITIONAL_NOTES}}": clean(additional_notes)
}

for placeholder, value in replacements.items():
    template = template.replace(placeholder, value)


# -----------------------------
# Save generated prompt
# -----------------------------

output_file = "output/PBIE_Request_001.md"

with open(output_file, "w", encoding="utf-8") as file:
    file.write(template)

print("✅ Prompt generated successfully!")
print(f"Saved to: {output_file}")