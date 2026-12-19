
import requests

def search_orcid(first_name, last_name):

    url = "https://pub.orcid.org/v3.0/search/"

    query = (
        f'given-names:"{first_name}" AND '
        f'family-name:"{last_name}"'
    )

    headers = {
        "Accept": "application/vnd.orcid+json"
    }

    params = {
        "q": query,
        "rows": 10
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    results = data.get("result", [])

    if not results:
        print("No ORCID records found.")
        return

    print(f"Found {len(results)} results:\n")

    for result in results:
        orcid = result["orcid-identifier"]["path"]

        print("ORCID ID:", orcid)
        print("Profile:", f"https://orcid.org/{orcid}")
        print("-" * 40)


# Example
search_orcid("Erwann", "Bocquillon")

