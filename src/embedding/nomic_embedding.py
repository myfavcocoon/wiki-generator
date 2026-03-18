from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer(
    "nomic-ai/nomic-embed-text-v1",
    trust_remote_code=True
)


def embed_documents(texts):

    texts = ["search_document: " + t for t in texts]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True
    )

    if embeddings.ndim == 1:
        embeddings = np.expand_dims(embeddings, axis=0)

    return embeddings.tolist()


def embed_query(text):

    text = "search_query: " + text

    embedding = model.encode(
        [text],
        normalize_embeddings=True,
        convert_to_numpy=True
    )

    return embedding[0].tolist()