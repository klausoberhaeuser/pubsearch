
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCIENTIST_FILE = PROJECT_ROOT / "data" / "scientists.json"


def load_scientists():
    with open(SCIENTIST_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data["scientists"]


def select_scientist(query):
    results = search_scientists(query)

    if not results:
        print("No scientists found.")
        return None

    print("\nMatching scientists:\n")

    for i, scientist in enumerate(results, start=1):
        print(f"{i}. {scientist['name']} "
              f"(OpenAlex ID: {scientist['openalex_id']})")

    while True:
        try:
            selection = int(input("\nSelect a scientist by number: "))

            if 1 <= selection <= len(results):
                return results[selection - 1]

            print("Invalid selection. Please choose a listed number.")

        except ValueError:
            print("Please enter a number.")


def search_scientists(query):
    scientists = load_scientists()
    query = query.lower().strip()

    matches = []

    for scientist in scientists:
        names = [
            scientist["name"],
            *scientist.get("alternative_names", [])
        ]

        if any(query in name.lower() for name in names):
            matches.append(scientist)

    return matches
