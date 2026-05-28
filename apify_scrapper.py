from apify_client import ApifyClient
from dotenv import load_dotenv
import gspread
from google.oauth2.service_account import Credentials
from collections import Counter
import os
import json
import re
from datetime import datetime

load_dotenv()
APIFY_KEY = os.getenv("APIFY_KEY")

client = ApifyClient(APIFY_KEY)

# ── Step 1: Run LinkedIn Jobs Scraper ─────────────────────────
print("🚀 Running LinkedIn Jobs scraper...")


from urllib.parse import urlparse, parse_qs, unquote

def extract_real_url(redirect_url: str) -> str:
    """Extracts the real URL from a LinkedIn redirect URL."""
    if not redirect_url:
        return ""
    
    # If it's not a LinkedIn redirect, return as-is
    if "linkedin.com/redir/redirect" not in redirect_url:
        return redirect_url
    
    # Parse the query string and extract the 'url' parameter
    parsed = urlparse(redirect_url)
    params = parse_qs(parsed.query)
    real_url = params.get("url", [""])[0]
    
    return unquote(real_url)  # decode %3A%2F%2F → ://

run_input = {
    "startUrls": [],
    "keyword": ["Customer Support Specialist","Technical Support Specialist","Support Specialist"],
    "location": "Australia, Europe",
    "distance": "",
    "publishedAt": "r86400",
    "jobType": [],
    "experienceLevel": ["entry-level", "associate"],
    "workType": ["remote"],
    "salaryBase": "",
    "maxItems": 10,
    "saveOnlyUniqueItems": False,
    "cleanDescription": True,
    "enrichCompanyData": True,
}

run = client.actor("Wnbk97HLf3dKIZ8ja").call(run_input=run_input)
raw_results = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"✅ Scraped {len(raw_results)} jobs")

# ── Step 2: Extract fields from first scraper ──────────────────
FIELDS = [
    "jobId", "jobTitle", "jobUrl", "jobDescription",
    "companyName", "location", "publishedAt", "publishedDate",
    "contractType", "experienceLevel", "workType",
    "sector", "searchString", "companyEmployeeCount",
    "companyUrl", "companyWebsite",   # ✅ added
]

extracted = []
for item in raw_results:
    row = {field: item.get(field, "") for field in FIELDS}
    
    # ✅ Clean up LinkedIn redirect URLs
    row["companyWebsite"] = extract_real_url(row.get("companyWebsite", ""))
    
    extracted.append(row)

# Build company → unique job titles map from first scraper
company_to_titles = {}
for row in extracted:
    company = row["companyName"]
    title   = row["jobTitle"] or ""
    if company not in company_to_titles:
        company_to_titles[company] = []
    if title and title not in company_to_titles[company]:
        company_to_titles[company].append(title)

company_names = list({row["companyName"] for row in extracted if row["companyName"]})
print(f"📋 Found {len(company_names)} unique companies: {', '.join(company_names[:5])}{'...' if len(company_names) > 5 else ''}")

# ── Step 3: Run Repeatability Checker + Save Company JSON ──────
print("\n🔍 Running repeatability check...")

def normalize(title):
    return re.sub(r'[^a-z0-9 ]', '', title.lower().strip())

STOP_WORDS = {"senior", "junior", "lead", "staff", "principal", "remote",
              "contract", "part", "full", "time", "at", "and", "or", "the"}

# Folder to store company JSON files
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_folder = f"company_jobs_{timestamp}"
os.makedirs(output_folder, exist_ok=True)

company_job_titles = {}
company_raw_jobs   = {}

for company in company_names:
    job_titles_for_company = company_to_titles.get(company, [])
    job_title_str = job_titles_for_company[0] if job_titles_for_company else ""

    print(f"   Checking: {company} (searching for: '{job_title_str}')")

    repeat_input = {
        "job_title": job_title_str,
        "location": "",
        "jobs_entries": 15,
        "company_names": [company],
        "start_jobs": 0,
    }

    try:
        repeat_run = client.actor("JkfTWxtpgfvcRQn3p").call(run_input=repeat_input)
        items = list(client.dataset(repeat_run.default_dataset_id).iterate_items())

        company_raw_jobs[company] = items

        titles = [item.get("job_title") or item.get("jobTitle") or "" for item in items]
        company_job_titles[company] = [t.lower().strip() for t in titles if t]

        safe_name = re.sub(r'[^\w\-]', '_', company)
        company_data = {
            "company": company,
            "searched_job_title": job_title_str,
            "scraped_at": datetime.now().isoformat(),
            "total_jobs": len(items),
            "jobs": items
        }
        filepath = os.path.join(output_folder, f"{safe_name}.json")
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(company_data, f, indent=2, ensure_ascii=False)

        print(f"   ✅ {len(items)} jobs saved → {filepath}")

    except Exception as e:
        print(f"   ⚠️  Failed for {company}: {e}")
        company_job_titles[company] = []
        company_raw_jobs[company] = []

# ── Step 4: Count repeatability for each job ──────────────────
for row in extracted:
    company   = row["companyName"]
    job_title = normalize(row["jobTitle"] or "")
    titles_list = company_job_titles.get(company, [])

    keywords = [w for w in job_title.split() if w not in STOP_WORDS and len(w) > 2]

    count = sum(
        1 for t in titles_list
        if any(kw in normalize(t) for kw in keywords)
    )
    row["Repeatability"] = count
    print(f"   {company} | '{row['jobTitle']}' → {count}/{len(titles_list)} matches")

print(f"\n✅ Repeatability scores calculated")

# ── Step 5: Save master JSON ──────────────────────────────────
master_file = os.path.join(output_folder, "_master_jobs.json")
with open(master_file, "w", encoding="utf-8") as f:
    json.dump(extracted, f, indent=2, ensure_ascii=False)
print(f"💾 Master JSON saved → {master_file}")

# ── Step 6: Save summary JSON ─────────────────────────────────
summary = {
    "run_at": timestamp,
    "total_scraped": len(extracted),
    "companies": {
        company: {
            "searched_job_title": company_to_titles.get(company, [""])[0],
            "total_jobs_last_15": len(company_raw_jobs.get(company, [])),
            "jobs": company_raw_jobs.get(company, [])
        }
        for company in company_names
    }
}
summary_file = os.path.join(output_folder, "_summary.json")
with open(summary_file, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)
print(f"💾 Summary JSON saved → {summary_file}")

# ── Step 7: Push ONLY NEW rows to Google Sheets ───────────────
print("\n📊 Writing new jobs to Google Sheets...")

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]
creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
gc = gspread.authorize(creds)

SHEET_NAME = "LinkedIn_Scrapper_v2"
HEADERS = FIELDS + ["Repeatability"]

try:
    spreadsheet = gc.open(SHEET_NAME)
    ws = spreadsheet.sheet1
except gspread.SpreadsheetNotFound:
    spreadsheet = gc.create(SHEET_NAME)
    ws = spreadsheet.sheet1

# ── Check existing data ────────────────────────────────────────
existing_data = ws.get_all_values()

if not existing_data:
    # Sheet is empty — write header + all rows
    ws.append_row(HEADERS)
    existing_job_ids = set()
    print("   Sheet is empty, writing header and all rows...")
else:
    # Sheet has data — collect existing jobIds to avoid duplicates
    header_row = existing_data[0]
    try:
        job_id_col_index = header_row.index("jobId")
    except ValueError:
        # Header missing jobId column — reset sheet
        ws.clear()
        ws.append_row(HEADERS)
        existing_job_ids = set()
        print("   Header mismatch, resetting sheet...")
    else:
        existing_job_ids = {
            row[job_id_col_index]
            for row in existing_data[1:]  # skip header
            if len(row) > job_id_col_index
        }
        print(f"   Found {len(existing_job_ids)} existing job IDs in sheet")

# ── Filter to only new jobs ────────────────────────────────────
new_rows = [
    [row.get(field, "") for field in HEADERS]
    for row in extracted
    if str(row.get("jobId", "")) not in existing_job_ids
]

if new_rows:
    ws.append_rows(new_rows, value_input_option="RAW")
    print(f"✅ Added {len(new_rows)} new rows to '{SHEET_NAME}' (skipped {len(extracted) - len(new_rows)} duplicates)")
else:
    print(f"⏭️  No new jobs to add — all {len(extracted)} jobs already exist in sheet")

print(f"🔗 https://docs.google.com/spreadsheets/d/{spreadsheet.id}")