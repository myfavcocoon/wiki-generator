import requests
from config import TAVILY_API_KEY

SEARCH_URL = "https://api.tavily.com/search"
EXTRACT_URL = "https://api.tavily.com/extract"


def search(query, k=5):

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": query,
        "max_results": k
    }

    res = requests.post(SEARCH_URL, json=payload)
    res.raise_for_status()

    return res.json()["results"]


def extract(urls):

    payload = {
        "api_key": TAVILY_API_KEY,
        "urls": urls,
        "include_images": False,
    }

    res = requests.post(EXTRACT_URL, json=payload)
    res.raise_for_status()

    return res.json()["results"]


def search_and_extract(query, k=5):

    results = search(query, k)

    urls = [r["url"] for r in results]

    docs = extract(urls)

    for i, doc in enumerate(docs, start=1):
        doc["doc_id"] = i

    return docs