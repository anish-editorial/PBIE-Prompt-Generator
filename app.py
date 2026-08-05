import streamlit as st
import gspread
from google.oauth2.service_account import Credentials
import pandas as pd


# -----------------------------
# Page Settings
# -----------------------------

st.set_page_config(
    page_title="PBIE Prompt Generator",
    page_icon="📚"
)


st.title("📚 PBIE Prompt Generator")

st.caption(
    "Prototype created by Anish during the Packt interview process. "
    "This proof of concept demonstrates the potential of AI-assisted workflows for publishing intelligence."
)

st.write(
    "Generate standardized Packt Book Intelligence Engine prompts from Google Form responses."
)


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


# -----------------------------
# Select Request
# -----------------------------

request_number = st.selectbox(
    "Select a PBIE Request",
    range(1, len(responses) + 1)
)


row = responses[request_number - 1]


st.subheader("Book Information")

st.write(row["Book URL"])

st.write(
    "Audience:",
    row["Who is the report for?"]
)


# -----------------------------
# Generate Prompt
# -----------------------------

if st.button("Generate PBIE Prompt"):

    with open("pbie_template.md", "r", encoding="utf-8") as file:
        template = file.read()


    replacements = {

        "{{BOOK_URL}}": row.get("Book URL", ""),

        "{{ANALYSIS_PURPOSE}}":
            row.get("Analysis Purpose", ""),

        "{{BUSINESS_OBJECTIVE}}":
            row.get("Business Objective", ""),

        "{{REPORT_AUDIENCE}}":
            row.get("Who is the report for?", ""),

        "{{INTERNAL_INSIGHTS}}":
            row.get(
                "Are there any internal insights PBIE should consider?\n\nExamples:\n- Sales have declined over the past six months.\n- Readers requested more hands-on labs.\n- We plan to launch a second edition next year.",
                ""
            ),

        "{{PRIORITY_AREAS}}":
            row.get(
                "Which areas should PBIE emphasize?\n\nPBIE will still perform the complete analysis; these selections only increase the depth of these sections.",
                ""
            ),

        "{{ANALYSIS_DEPTH}}":
            row.get("Analysis Depth", ""),

        "{{ADDITIONAL_NOTES}}":
            row.get("Additional Notes", "")
    }


    for placeholder, value in replacements.items():
        if value == "":
            value = "NO USER INPUT PROVIDED"

        template = template.replace(
            placeholder,
            str(value)
        )


    st.success("PBIE Prompt Generated")


    st.text_area(
        "Generated Prompt",
        template,
        height=600
    )


    st.download_button(
        label="Download Prompt",
        data=template,
        file_name="PBIE_Prompt.md",
        mime="text/markdown"
    )