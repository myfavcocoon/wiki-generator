import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP
from processing.normalizer import normalize_text


splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)


def split_paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def chunk_documents(docs, concept):

    chunks = []

    for doc in docs:

        text = doc["content"]
        url = doc["url"]
        title = doc.get("title", "")
        doc_id = doc["doc_id"]

        paragraphs = split_paragraphs(text)

        chunk_idx = 0

        for para in paragraphs:

            if len(para) <= CHUNK_SIZE:

                chunk_text = normalize_text(para)

                chunks.append({
                    "chunk_id": f"{doc_id}_{chunk_idx}",
                    "doc_id": doc_id,
                    "text": chunk_text,
                    "source": url,
                    "title": title,
                    "concept": concept
                })

                chunk_idx += 1

            else:
                parts = splitter.split_text(para)

                for p in parts:

                    chunk_text = normalize_text(p)

                    chunks.append({
                        "chunk_id": f"{doc_id}_{chunk_idx}",
                        "doc_id": doc_id,
                        "text": chunk_text,
                        "source": url,
                        "title": title,
                        "concept": concept
                    })

                    chunk_idx += 1

    return chunks