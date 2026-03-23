"""
Nomic embedding helpers: SentenceTransformer on GPU when CUDA is available,
batched encoding for documents and queries.
"""

from __future__ import annotations

from typing import Sequence

import numpy as np
import torch
from sentence_transformers import SentenceTransformer

# Prefixes must stay aligned with the Nomic embedding contract.
_PREFIX_DOC = "search_document: "
_PREFIX_QUERY = "search_query: "

_MODEL_NAME = "nomic-ai/nomic-embed-text-v1"
# Throughput vs memory; SentenceTransformer passes this to the underlying encode.
_DEFAULT_ENCODE_BATCH_SIZE = 32

_device: str = "cuda" if torch.cuda.is_available() else "cpu"

model = SentenceTransformer(
    _MODEL_NAME,
    trust_remote_code=True,
    device=_device,
)


def _as_2d_array(embeddings: np.ndarray) -> np.ndarray:
    """Ensure shape (n, dim) for downstream .tolist()."""
    if embeddings.ndim == 1:
        return np.expand_dims(embeddings, axis=0)
    return embeddings


def embed_documents(
    texts: Sequence[str],
    batch_size: int | None = None,
) -> list[list[float]]:
    """
    Embed all document chunks in one (internally batched) encode call.

    Return type matches the previous API: list of embedding vectors as Python floats.
    """
    if not texts:
        return []

    prefixed = [_PREFIX_DOC + t for t in texts]
    bs = batch_size if batch_size is not None else _DEFAULT_ENCODE_BATCH_SIZE

    embeddings = model.encode(
        list(prefixed),
        batch_size=bs,
        normalize_embeddings=True,
        convert_to_numpy=True,
    )
    embeddings = _as_2d_array(np.asarray(embeddings, dtype=np.float32))
    return embeddings.tolist()


def embed_queries(
    queries: Sequence[str],
    batch_size: int | None = None,
) -> list[list[float]]:
    """
    Embed multiple queries in one batched encode (GPU when available).

    Use this when you have several queries at once; avoids per-query encode overhead.
    """
    if not queries:
        return []

    prefixed = [_PREFIX_QUERY + q for q in queries]
    bs = batch_size if batch_size is not None else _DEFAULT_ENCODE_BATCH_SIZE

    embeddings = model.encode(
        list(prefixed),
        batch_size=bs,
        normalize_embeddings=True,
        convert_to_numpy=True,
    )
    embeddings = _as_2d_array(np.asarray(embeddings, dtype=np.float32))
    return embeddings.tolist()


def embed_query(text: str) -> list[float]:
    """
    Single-query embedding; runs on GPU with the same path as batched queries.

    Return type unchanged: one flat list of floats.
    """
    vectors = embed_queries([text])
    return vectors[0]
