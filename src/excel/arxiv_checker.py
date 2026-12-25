import requests
import pandas as pd
from openpyxl import load_workbook
from pathlib import Path

# =====================================================
# SETTINGS
# =====================================================

# Get project root (parent of src/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_DIR = PROJECT_ROOT / "input"
OUTPUT_DIR = PROJECT_ROOT / "output"

# Find Excel files in input folder
excel_files = list(INPUT_DIR.glob("*.xlsx"))

if not excel_files:
    raise FileNotFoundError(
        f"No Excel file found in: {INPUT_DIR}"
    )

if len(excel_files) > 1:
    raise ValueError(
        f"More than one Excel file found in: {INPUT_DIR}. "
        "Please leave only one Excel file in the input folder."
    )

input_file = excel_files[0]
output_file = OUTPUT_DIR / f"{input_file.stem}_checked.xlsx"
# =====================================================
# LOAD EXCEL FILE
# =====================================================

wb = load_workbook(input_file)
ws = wb.active

# Define column names
columns = ws.iter_rows(values_only=True)
header = next(columns)

# Find indices of relevant columns
doi_index = header.index("DOI")
new_url_index = header.index("Neue URL")

# =====================================================
# OPENALEX API
# =====================================================

def get_openalex_data(doi):
    doi_url = f"https://api.openalex.org/works?filter=doi:{doi}"

    response = requests.get(doi_url, timeout=30)

    if response.status_code == 200:
        data = response.json()

        if data.get("results"):
            work = data["results"][0]

            if "type" in work:
                types = work["type"]

                if any(t not in ["preprint", "repository", "education", "facility"] for t in types):
                    if "doi" in work:
                        return work["doi"]

    return None


# Check whether DOI URL points to something other than arXiv
def is_valid_doi_url(doi_url):
    return "10.48550/arxiv" not in doi_url.lower()


# =====================================================
# PROCESS EXCEL FILE
# =====================================================

for row in range(2, ws.max_row + 1):
    doi = ws.cell(row=row, column=doi_index + 1).value

    if doi:
        new_doi = get_openalex_data(doi)

        if new_doi and is_valid_doi_url(new_doi):
            ws.cell(row=row, column=new_url_index + 1, value=new_doi)


# =====================================================
# SAVE RESULT
# =====================================================

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

wb.save(output_file)

print(f"Processing complete. Output saved to: {output_file}")
