
import pandas as pd
import json
import re
from pathlib import Path
from urllib.parse import urlparse


# =====================================================
# SETTINGS
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = PROJECT_ROOT / "input"
OUTPUT_DIR = PROJECT_ROOT / "output"


# =====================================================
# 1. LOAD EXCEL FILE
# =====================================================

def load_excel():

    # Find all Excel files in input directory
    excel_files = list(INPUT_DIR.glob("*.xlsx"))

    if not excel_files:
        print("No Excel files found in input directory.")
        return None, None, None

    print("\nAvailable Excel files:\n")

    for i, file in enumerate(excel_files, start=1):
        print(f"{i}. {file.name}")

    while True:
        try:
            selection = int(input("\nSelect Excel file: ")) - 1

            if 0 <= selection < len(excel_files):
                file_path = excel_files[selection]
                break

            print("Invalid selection.")

        except ValueError:
            print("Please enter a number.")

    # Load selected Excel file
    try:
        excel = pd.ExcelFile(file_path)

        print("\nAvailable sheets:\n")

        for i, sheet in enumerate(excel.sheet_names, start=1):
            print(f"{i}. {sheet}")

        selection = int(input("\nSelect sheet: ")) - 1

        if not 0 <= selection < len(excel.sheet_names):
            print("Invalid selection.")
            return None, None, None

        sheet_name = excel.sheet_names[selection]

        df = pd.read_excel(file_path, sheet_name=sheet_name)

        return df, file_path, sheet_name

    except Exception as e:
        print(f"Error loading Excel file: {e}")
        return None, None, None

# =====================================================
# 2. DISPLAY COLUMNS AND PREVIEW
# =====================================================

def select_column(df):

    print("\nAvailable columns:\n")

    for i, column in enumerate(df.columns, start=1):

        print(f"\n{i}. {column}")

        # Show first 3 non-empty values
        examples = df[column].dropna().head(3)

        for value in examples:

            value = str(value)

            # Truncate long values
            if len(value) > 70:
                value = value[:67] + "..."

            print(f"   {value}")

    while True:
        try:
            selection = int(input("\nSelect column by number: ")) - 1

            if 0 <= selection < len(df.columns):
                return df.columns[selection]

            print("Invalid selection.")

        except ValueError:
            print("Please enter a number.")

# =====================================================
# 3. NORMALIZE AND VALIDATE IDENTIFIERS
# =====================================================

DOI_PATTERN = re.compile(
    r"10\.\d{4,9}/[-._;()/:A-Z0-9]+",
    re.IGNORECASE
)

ARXIV_PATTERN = re.compile(
    r"(?:\d{4}\.\d{4,5}|"
    r"[a-z-]+(?:\.[A-Z]{2})?/\d{7})"
    r"(?:v\d+)?",
    re.IGNORECASE
)


def normalize_identifier(value):

    if pd.isna(value):
        return None

    value = str(value).strip()

    if not value:
        return None

    # Remove common prefixes
    value = re.sub(r"^(doi:)\s*", "", value, flags=re.IGNORECASE)
    value = re.sub(r"^arxiv:\s*", "", value, flags=re.IGNORECASE)

    # Handle URLs
    if value.lower().startswith(("http://", "https://")):

        parsed = urlparse(value)
        domain = parsed.netloc.lower().removeprefix("www.")

        if domain in ("doi.org", "dx.doi.org"):
            value = parsed.path.lstrip("/")

        elif domain in ("arxiv.org", "export.arxiv.org"):
            path = parsed.path.strip("/")

            # Accept /abs/ and /pdf/ URLs
            match = re.match(
                r"(?:abs|pdf)/(.+?)(?:\.pdf)?$",
                path,
                re.IGNORECASE
            )

            if match:
                value = match.group(1)
            else:
                return None

        else:
            return None

    # Remove URL query parameters and fragments
    value = value.split("?")[0].split("#")[0].strip()

    # Check DOI
    doi_match = DOI_PATTERN.fullmatch(value.rstrip(".,;"))

    if doi_match:
        doi = doi_match.group(0)

        # Identify DOIs belonging to arXiv
        if doi.lower().startswith("10.48550/arxiv."):
            arxiv_id = doi.split("/", 1)[1]
            arxiv_id = arxiv_id.replace("arXiv.", "", 1)

            return {
                "type": "arxiv_doi",
                "id": arxiv_id,
                "doi": doi
            }

        return {
            "type": "doi",
            "id": doi
        }

    # Check arXiv
    arxiv_match = ARXIV_PATTERN.fullmatch(value.rstrip(".,;"))

    if arxiv_match:
        return {
            "type": "arxiv",
            "id": arxiv_match.group(0)
        }

    return None


# =====================================================
# 4. PROCESS SELECTED COLUMN
# =====================================================

def process_column(df, column):

    valid = []
    invalid = []

    for row_index, value in df[column].items():

        identifier = normalize_identifier(value)

        if identifier:

            valid.append({
                "type": identifier["type"],
                "id": identifier["id"],
                "source_value": str(value),
                "excel_row": int(row_index) + 2
            })

        elif not pd.isna(value) and str(value).strip():

            invalid.append({
                "value": str(value),
                "excel_row": int(row_index) + 2
            })

    return valid, invalid


# =====================================================
# 5. DISPLAY VALIDATION RESULTS
# =====================================================

def display_results(valid, invalid):

    dois = sum(1 for item in valid if item["type"] == "doi")

    arxiv = sum(
        1 for item in valid
        if item["type"] in ("arxiv", "arxiv_doi")
    )

    arxiv_doi = sum(
        1 for item in valid if item["type"] == "arxiv_doi"
    )

    print("\nValidation results:")
    print("-------------------")
    print(f"Valid identifiers: {len(valid)}")
    print(f"DOIs:              {dois}")
    print(f"arXiv IDs:         {arxiv}")
    print(f"  Direct arXiv IDs: {arxiv - arxiv_doi}")
    print(f"  arXiv DOIs:       {arxiv_doi}")
    print(f"Invalid entries:   {len(invalid)}")

    if invalid:
        print("\nInvalid entries:\n")

        for item in invalid[:20]:
            print(f"Row {item['excel_row']}: {item['value']}")

        if len(invalid) > 20:
            print(f"... and {len(invalid) - 20} more.")

# =====================================================
# 6. EXPORT JSON
# =====================================================

def export_json(valid, invalid, file_path, sheet_name, column):

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "publication_identifiers.json"

    data = {
        "source_file": file_path.name,
        "sheet": sheet_name,
        "column": str(column),
        "total_valid": len(valid),
        "total_invalid": len(invalid),
        "publications": valid,
        "invalid_entries": invalid
    }

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"\nJSON exported to: {output_file}")


# =====================================================
# MAIN
# =====================================================

def main():

    df, file_path, sheet_name = load_excel()

    if df is None:
        return

    column = select_column(df)

    valid, invalid = process_column(df, column)

    display_results(valid, invalid)

    if not valid:
        print("\nNo valid identifiers found. Nothing exported.")
        return

    confirm = input("\nExport valid identifiers to JSON? (y/n): ")

    if confirm.lower() == "y":

        export_json(
            valid,
            invalid,
            file_path,
            sheet_name,
            column
        )

    else:
        print("Export cancelled.")


if __name__ == "__main__":
    main()
