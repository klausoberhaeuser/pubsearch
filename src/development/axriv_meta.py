import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET

NS = {"atom": "http://www.w3.org/2005/Atom"}

def get_arxiv_metadata(arxiv_ids: list[str]) -> list[dict]:

    params = {
        "id_list": ",".join(arxiv_ids)
    }

    url = (
        "https://export.arxiv.org/api/query?"
        + urllib.parse.urlencode(params)
    )

    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Pubsearch/1.0"}
    )

    with urllib.request.urlopen(req, timeout=30) as resp:
        root = ET.fromstring(resp.read())

    results = []

    for entry in root.findall("atom:entry", NS):

        title = " ".join(
            (entry.findtext("atom:title", namespaces=NS) or "").split()
        )

        authors = [
            a.findtext("atom:name", namespaces=NS)
            for a in entry.findall("atom:author", NS)
        ]

        published = entry.findtext(
            "atom:published", namespaces=NS
        ) or ""

        updated = entry.findtext(
            "atom:updated", namespaces=NS
        ) or ""

        arxiv_url = entry.findtext(
            "atom:id", namespaces=NS
        ) or ""

        abstract = " ".join(
            (entry.findtext("atom:summary", namespaces=NS) or "").split()
        )

        results.append({
            "arxiv_id": arxiv_url.split("/abs/")[-1],
            "title": title,
            "authors": authors,
            "abstract": abstract,
            "year": published[:4] or None,
            "published": published,
            "updated": updated,
        })

    return results


papers = get_arxiv_metadata([
    "2612.26230",
    "2611.35242",
    "2611.25740",
])

for paper in papers:
    print(paper["title"])
    print(paper["authors"])