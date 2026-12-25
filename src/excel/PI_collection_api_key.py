import requests
import pandas as pd
import time
import os

from pathlib import Path
from dotenv import load_dotenv


# =====================================================
# LOAD ENVIRONMENT VARIABLES
# =====================================================

# Get project root (adjusted to your current folder structure)
REPO_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(REPO_ROOT / ".env")

OPENALEX_API_KEY = os.getenv("OPENALEX_API_KEY")

if not OPENALEX_API_KEY:
    raise RuntimeError(
        "OPENALEX_API_KEY not found. "
        "Please configure your .env file."
    )


# =====================================================
# PATH CONFIGURATION
# =====================================================

# Git repository root
REPO_ROOT = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(REPO_ROOT / ".env")

# Project directories
INPUT_DIR = REPO_ROOT / "input"
OUTPUT_DIR = REPO_ROOT / "output"
DATA_DIR = REPO_ROOT / "data"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# =====================================================
# API CONFIGURATION
# =====================================================

OPENALEX_API_KEY = os.getenv("OPENALEX_API_KEY")

if not OPENALEX_API_KEY:
    raise RuntimeError(
        "OPENALEX_API_KEY not found. "
        "Please configure your .env file."
    )

BASE_URL = "https://api.openalex.org"

HEADERS = {
    "Authorization": f"Bearer {OPENALEX_API_KEY}"
}

# =====================================================
# SETTINGS
# =====================================================

PERSON_NAME = "Erwann Bocquillon"

START_YEAR = 2026
END_YEAR = None

SAFE_NAME = PERSON_NAME.replace(" ", "_")

OUTPUT_FILE = OUTPUT_DIR / f"{SAFE_NAME}_collection.xlsx"


BASE_URL = "https://api.openalex.org"
# =====================================================
# GENERIC API REQUEST WITH CURSOR PAGINATION
# =====================================================


def get_all_results(endpoint, params):

    results = []
    cursor = "*"

    while cursor:

        current_params = params.copy()
        current_params["cursor"] = cursor
        current_params["per-page"] = 100
        current_params["corpus"] = "all"

        response = requests.get(
            f"{BASE_URL}/{endpoint}",
            params=current_params,
            headers=HEADERS,
            timeout=60
        )

        if response.status_code == 429:
            wait_time = int(response.headers.get("Retry-After", 10))
            print(f"Rate limited. Waiting {wait_time} seconds...")
            time.sleep(wait_time)
            continue

        response.raise_for_status()

        data = response.json()

        batch = data.get("results", [])
        results.extend(batch)

        print(f"Retrieved: {len(results)} records")

        cursor = data.get("meta", {}).get("next_cursor")

        if not batch:
            break

        time.sleep(0.1)

    return results

# =====================================================
# 1. SEARCH AUTHOR
# =====================================================

def search_author(name):

    response = requests.get(
        f"{BASE_URL}/authors",
        params={
            "search": name,
            "per-page": 10
        },
        timeout=30
    )

    response.raise_for_status()

    authors = response.json().get("results", [])

    if not authors:
        raise ValueError("No author found.")

    print("\nPossible authors:\n")

    for i, author in enumerate(authors):

        print(
            f"{i}: {author.get('display_name')} | "
            f"Works: {author.get('works_count')} | "
            f"ID: {author.get('id')} | "
            f"ORCID: {author.get('orcid')}"
        )

    selection = int(input("\nSelect correct author number: "))

    if selection not in range(len(authors)):
        raise ValueError("Invalid selection.")

    return authors[selection]

# =====================================================
# 2. BUILD YEAR FILTER
# =====================================================

def build_year_filter():

    filters = [
        f"from_publication_date:{START_YEAR}-01-01"
    ]

    if END_YEAR is not None:
        filters.append(
            f"to_publication_date:{END_YEAR}-12-31"
        )

    return ",".join(filters)

# =====================================================
# 3. SEARCH VIA AUTHOR ID
# =====================================================

def search_by_author_id(author_id):

    print("\nSearching via Author ID...")

    params = {
        "filter": (
            f"authorships.author.id:{author_id},"
            f"{build_year_filter()}"
        )
    }

    return get_all_results("works", params)

# =====================================================
# 4. SEARCH VIA RAW AUTHOR NAME
# =====================================================

def search_by_name(name):

    print("\nSearching via published author name...")

    params = {
        "filter": (
            f'raw_author_name.search:"{name}",'
            f"{build_year_filter()}"
        )
    }

    return get_all_results("works", params)

# =====================================================
# 5. EXTRACT PUBLICATION DATA
# =====================================================


def extract_data(works, source):

    publications = []

    for work in works:

        authorships = work.get("authorships") or []

        authors = []
        author_ids = []

        for a in authorships:

            author = a.get("author") or {}

            authors.append(
                author.get("display_name") or ""
            )

            author_ids.append(
                author.get("id") or ""
            )

        location = work.get("primary_location") or {}
        journal = location.get("source") or {}

        oa = work.get("open_access") or {}
        biblio = work.get("biblio") or {}

        publications.append({

            "Title": work.get("title"),
            "Year": work.get("publication_year"),
            "Publication Date": work.get("publication_date"),

            "Type": work.get("type"),

            "DOI": work.get("doi"),
            "OpenAlex ID": work.get("id"),

            "Journal": journal.get("display_name"),

            "Authors": "; ".join(authors),
            "Author IDs": "; ".join(author_ids),

            "Volume": biblio.get("volume"),
            "Issue": biblio.get("issue"),

            "Is Open Access": oa.get("is_oa"),
            "OA URL": oa.get("oa_url"),

            "Found via": source

        })

    return publications

# =====================================================
# 6. MAIN
# =====================================================

def main():

    print("====================================")
    print("OPENALEX PUBLICATION SEARCH")
    print("====================================")

    # Identify author
    author = search_author(PERSON_NAME)

    author_id = author["id"]

    print("\nSelected author:")
    print(author.get("display_name"))
    print(author_id)

    # Search A: Author ID
    works_author = search_by_author_id(author_id)

    # Search B: Published author name
    works_name = search_by_name(PERSON_NAME)

    # Extract data
    data_author = extract_data(
        works_author,
        "Author ID"
    )

    data_name = extract_data(
        works_name,
        "Raw author name"
    )

    df_author = pd.DataFrame(data_author)
    df_name = pd.DataFrame(data_name)

    # =================================================
    # 7. MERGE RESULTS
    # =================================================

    df_combined = pd.concat(
        [df_author, df_name],
        ignore_index=True
    )

    # Identify records found by both methods
    if not df_combined.empty:

        df_combined["Found via"] = (
            df_combined.groupby("OpenAlex ID")["Found via"]
            .transform(
                lambda x: " + ".join(sorted(set(x)))
            )
        )

        # Remove duplicates
        df_combined = df_combined.drop_duplicates(
            subset=["OpenAlex ID"]
        )

        df_combined = df_combined.sort_values(
            by=["Year", "Title"],
            ascending=[False, True]
        )

    # =================================================
    # 8. EXPORT TO EXCEL
    # =================================================

    with pd.ExcelWriter(
        OUTPUT_FILE,
        engine="openpyxl"
    ) as writer:

        df_author.to_excel(
            writer,
            sheet_name="Author_ID",
            index=False
        )

        df_name.to_excel(
            writer,
            sheet_name="Name_Search",
            index=False
        )

        df_combined.to_excel(
            writer,
            sheet_name="Combined",
            index=False
        )


    # =================================================
    # 9. SUMMARY
    # =================================================

    print("\n====================================")
    print("SEARCH COMPLETED")
    print("====================================")

    print("Author:", author.get("display_name"))
    print("Author ID results:", len(df_author))
    print("Name search results:", len(df_name))
    print("Combined results:", len(df_combined))

    print("\nExcel saved:", OUTPUT_FILE.resolve())


if __name__ == "__main__":
    main()
