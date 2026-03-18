from retrieval.tavily_client import search_and_extract
from retrieval.document_store import save_documents
from processing.chunker import chunk_documents
from processing.normalizer import normalize_documents
from vector_store.faiss_client import upsert_chunks
from embedding.nomic_embedding import embed_documents


def ingest_concept(concept):

    query = "Overview of " + concept

    docs = search_and_extract(query, k=10)

    docs = normalize_documents(docs)

    save_documents(concept, docs)

    chunks = chunk_documents(docs, concept)

    embeddings = embed_documents([c["text"] for c in chunks])

    upsert_chunks(chunks, embeddings)
    return docs

