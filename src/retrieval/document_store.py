import json
from pathlib import Path


def save_documents(concept, docs):

    path = Path("data/sources")
    path.mkdir(parents=True, exist_ok=True)

    file = path / f"{concept}.json"

    with open(file, "w", encoding="utf8") as f:
        json.dump(docs, f, indent=2, ensure_ascii=False)