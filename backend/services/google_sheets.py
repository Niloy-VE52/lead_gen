import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

RAW_TAB = "Raw Leads"

VALIDATED_TAB = "Validated Leads"

HOLD_TAB = "Hold Leads"

REJECTED_TAB = "Rejected Leads"

RULINGS_TAB = "Rulings Log"

KPI_TAB = "Weekly KPIs"

def get_sheet(
    spreadsheet_name,
    worksheet_name
):

    creds = Credentials.from_service_account_file(
        "credentials.json",
        scopes=SCOPES
    )

    gc = gspread.authorize(creds)

    spreadsheet = gc.open(
        spreadsheet_name
    )

    return spreadsheet.worksheet(
        worksheet_name
    )

def append_jobs(
    spreadsheet_name,
    worksheet_name,
    headers,
    rows
):

    ws = get_sheet(
        spreadsheet_name,
        worksheet_name
    )

    existing = ws.get_all_values()

    if not existing:
        ws.append_row(headers)

    ws.append_rows(rows)