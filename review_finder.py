import requests
import gspread
from google.oauth2.service_account import Credentials
from dotenv import load_dotenv
import os
import time

load_dotenv()

# ── Config ─────────────────────────────────────────────────────
APIFY_TOKEN = os.getenv("APIFY_KEY")

ACTOR_URL = (
    "https://api.apify.com/v2/acts/"
    "getdataforme~glassdoor-reviews-scraper/"
    "run-sync-get-dataset-items"
)

SHEET_NAME     = "LinkedIn_Scrapper_v2"
REVIEW_COLUMNS = ["Reviews"]

# ── Google Sheets auth ─────────────────────────────────────────
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]
creds       = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
gc          = gspread.authorize(creds)
spreadsheet = gc.open(SHEET_NAME)
ws          = spreadsheet.sheet1

print(f"📄 Opened sheet: {SHEET_NAME}")

# ── Read existing sheet ────────────────────────────────────────
all_values = ws.get_all_values()
header_row = all_values[0]
data_rows  = all_values[1:]

print(f"   {len(data_rows)} data rows found")

# ── Expand sheet columns if needed ────────────────────────────
new_cols_needed = sum(1 for col in REVIEW_COLUMNS if col not in header_row)
total_needed    = len(header_row) + new_cols_needed

if total_needed > ws.col_count:
    ws.add_cols(total_needed - ws.col_count + 5)
    print(f"   📐 Expanded sheet to {total_needed + 5} columns")

# ── Add missing columns to header ─────────────────────────────
for col in REVIEW_COLUMNS:
    if col not in header_row:
        header_row.append(col)
        ws.update_cell(1, len(header_row), col)
        print(f"   ➕ Added column: {col}")

def col_index(name):
    return header_row.index(name)

def get_col(row, name):
    try:
        idx = col_index(name)
        return row[idx].strip() if idx < len(row) else ""
    except ValueError:
        return ""

# ── Fetch + concatenate 5 reviews into one string ─────────────
def get_reviews(company_name: str) -> str:
    try:
        payload = {"Keyword": company_name, "ItemLimit": 5}
        r = requests.post(
            ACTOR_URL,
            params={"token": APIFY_TOKEN},
            json=payload,
            timeout=60
        )
        r.raise_for_status()
        reviews = r.json()

        if not reviews:
            return ""

        # Sort by date descending, take top 5
        reviews = sorted(
            reviews,
            key=lambda x: x.get("review_date_time", ""),
            reverse=True
        )[:5]

        # Build one string per review, join all with |||
        review_strings = []
        for i, review in enumerate(reviews, 1):
            review_str = (
                f"[Review {i}] "
                f"Date: {review.get('review_date_time', '')} | "
                f"Rating: {review.get('rating_overall', '')} | "
                f"Title: {review.get('job_title', '')} | "
                f"Summary: {review.get('summary', '')} | "
                f"Pros: {review.get('pros', '')} | "
                f"Cons: {review.get('cons', '')}"
            )
            review_strings.append(review_str)

        return " ||| ".join(review_strings)

    except Exception as e:
        print(f"   ❌ Error fetching reviews for '{company_name}': {e}")
        return ""

# ── Loop through rows and update ───────────────────────────────
updated = 0
skipped = 0

for i, row in enumerate(data_rows):
    sheet_row_num = i + 2

    while len(row) < len(header_row):
        row.append("")

    company_name = get_col(row, "companyName")

    if not company_name:
        print(f"   Row {sheet_row_num}: No company name, skipping")
        skipped += 1
        continue

    # Skip if already fetched
    if get_col(row, "Reviews"):
        print(f"   Row {sheet_row_num}: '{company_name}' already has reviews, skipping")
        skipped += 1
        continue

    print(f"   Row {sheet_row_num}: Fetching reviews → {company_name}")

    reviews_str = get_reviews(company_name)

    if not reviews_str:
        print(f"   Row {sheet_row_num}: No reviews found for '{company_name}'")
        ws.update_cell(sheet_row_num, col_index("Reviews") + 1, "NOT_FOUND")
        skipped += 1
        continue

    ws.update_cell(sheet_row_num, col_index("Reviews") + 1, reviews_str)

    print(f"   ✅ {company_name} → reviews written")
    updated += 1

    time.sleep(1)

print(f"\n🎉 Done! {updated} rows updated, {skipped} skipped")
print(f"🔗 https://docs.google.com/spreadsheets/d/{spreadsheet.id}")