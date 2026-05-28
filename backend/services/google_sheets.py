import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

def get_sheet(sheet_name):
    creds = Credentials.from_service_account_file(
        "credentials.json",
        scopes=SCOPES
    )

    gc = gspread.authorize(creds)

    spreadsheet = gc.open(sheet_name)

    return spreadsheet.sheet1

def append_jobs(sheet_name, headers, rows):
    ws = get_sheet(sheet_name)

    existing = ws.get_all_values()

    if not existing:
        ws.append_row(headers)

    ws.append_rows(rows)