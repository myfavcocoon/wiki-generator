import numpy as np
import faiss

from embedding.nomic_embedding import embed_query

_index = None
_metadata = []
_dimension = None


def _l2_normalize(vectors: np.ndarray) -> np.ndarray:
    """L2-normalize vectors along axis 1 (rows)."""
    vectors = np.asarray(vectors, dtype="float32")
    if vectors.ndim == 1:
        vectors = vectors.reshape(1, -1)

    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return vectors / norms


def _ensure_index(dim: int):
    """Lazily create a FAISS IndexFlatIP (inner product) index.

    Raises:
        ValueError: If the incoming embedding dimensionality does not match the existing index.
    """
    global _index, _dimension
    if _index is None:
        _dimension = dim
        _index = faiss.IndexFlatIP(dim)
    elif dim != _dimension:
        raise ValueError(
            f"Embedding dimension mismatch: expected {_dimension}, got {dim}."
        )


def upsert_chunks(chunks, embeddings):
    """Add document chunks + embeddings to the local FAISS index."""

    global _metadata

    arr = np.asarray(embeddings, dtype="float32")
    if arr.ndim == 1:
        arr = arr[np.newaxis, :]

    if len(chunks) != arr.shape[0]:
        raise ValueError(
            f"Number of chunks ({len(chunks)}) must match number of embeddings ({arr.shape[0]})."
        )

    arr = _l2_normalize(arr)

    _ensure_index(arr.shape[1])

    _index.add(arr)

    for chunk in chunks:
        _metadata.append({
            "text": chunk.get("text"),
            "source": chunk.get("source"),
            "concept": chunk.get("concept"),
            "doc_id": chunk.get("doc_id"),
            "chunk_id": chunk.get("chunk_id"),
        })


def query_index(query, top_k=3):
    """Query the local FAISS index and return a Pinecone-like match list."""

    if _index is None or _index.ntotal == 0:
        return []

    query_vec = np.asarray(embed_query(query), dtype="float32")
    query_vec = _l2_normalize(query_vec)

    distances, indices = _index.search(query_vec, top_k)

    matches = []
    for score, idx in zip(distances[0], indices[0]):
        if idx < 0:
            continue

        metadata = _metadata[idx] if idx < len(_metadata) else {}
        matches.append({
            "id": str(idx),
            "score": float(score),
            "metadata": metadata,
        })

    return matches


def delete_all_vectors():
    """Clear all vectors and metadata from the in-memory store."""

    global _index, _metadata, _dimension
    _index = None
    _metadata = []
    _dimension = None
