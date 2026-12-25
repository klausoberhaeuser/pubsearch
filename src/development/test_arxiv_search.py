
import requests
import xml.etree.ElementTree as ET
from urllib.parse import quote

ARXIV_API = "https://export.arxiv.org/api/query"

ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV = "{http://arxiv.org/schemas/atom}"


def search_arxiv(author_name, max_results=100):
    params = {
        "search_query": f'au:"{author_name}"',
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending"
    }

    response = requests.get(
        ARXIV_API,
        params=params,
        timeout=30
    )
    response.raise_for_status()

    root = ET.fromstring(response.content)

    publications = []

    for entry in root.findall(f"{ATOM}entry"):
        arxiv_url = entry.findtext(f"{ATOM}id")

        authors = [
            author.findtext(f"{ATOM}name")
            for author in entry.findall(f"{ATOM}author")
        ]

        publication = {
            "arxiv_id": arxiv_url.rstrip("/").split("/")[-1],
            "title": entry.findtext(f"{ATOM}title").strip(),
            "authors": authors,
            "published": entry.findtext(f"{ATOM}published"),
            "updated": entry.findtext(f"{ATOM}updated"),
            "doi": entry.findtext(f"{ARXIV}doi"),
            "arxiv_url": arxiv_url,
            "primary_category": None
        }

        category = entry.find(
            f"{ARXIV}primary_category"
        )

        if category is not None:
            publication["primary_category"] = (
                category.attrib.get("term")
            )

        publications.append(publication)

    return publications


def get_scientist_publications(scientist):
    names = set(
        scientist.get("alternative_names", [])
    )
    names.add(scientist["name"])

    publications = {}

    for name in names:
        results = search_arxiv(name)

        for publication in results:
            arxiv_id = publication["arxiv_id"]

            if arxiv_id not in publications:
                publications[arxiv_id] = publication

    return list(publications.values())

if __name__ == "__main__":

    author_name = "Markus Müller"

    results = search_arxiv(author_name)

    print(f"\nFound {len(results)} publications:\n")

    for paper in results:
        print("------------------------------")
        print("Title:", paper["title"])
        print("Authors:", ", ".join(paper["authors"]))
        print("arXiv ID:", paper["arxiv_id"])
        print("DOI:", paper["doi"])
        print("Published:", paper["published"])
        print("URL:", paper["arxiv_url"])
