from vector_store.faiss_client import query_index


def _parse_chunk_idx(chunk_id):
    # chunk_id format from chunker: "{doc_id}_{chunk_idx}"
    if not chunk_id:
        return None
    s = str(chunk_id)
    if "_" not in s:
        return None
    tail = s.rsplit("_", 1)[-1]
    try:
        return int(tail)
    except Exception:
        return None


def retrieve_context(query, top_k=5):
    matches = query_index(query, top_k)

    contexts = []
    doc_refs = []

    for m in matches:
        metadata = m.get("metadata", {})

        contexts.append(metadata.get("text"))

        doc_id = metadata.get("doc_id")  # keep numeric doc id
        chunk_id = metadata.get("chunk_id")
        chunk_idx = _parse_chunk_idx(chunk_id)

        doc_refs.append({
            "doc_id": doc_id,
            "chunk_id": chunk_id,
            "chunk_idx": chunk_idx,
            "title": metadata.get("title"),
            "url": metadata.get("source") or metadata.get("url"),
        })

    return contexts, doc_refs