import os
import json
from pathlib import Path

import faiss
import numpy as np

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer


load_dotenv()

DATA_DIR = Path("data")

VERSION = os.getenv("RAG_VERSION", "v1").lower()

MODEL_NAME = "BAAI/bge-small-en-v1.5"

QUERY_PREFIX = (
    "Represent this sentence for searching "
    "relevant passages: "
)

if VERSION == "v2":

    CHUNKS_FILE = DATA_DIR / "chunks_v2.json"
    INDEX_FILE = DATA_DIR / "faiss_v2.index"

elif VERSION == "v1":

    CHUNKS_FILE = DATA_DIR / "chunks.json"
    INDEX_FILE = DATA_DIR / "faiss.index"

else:

    raise ValueError(
        f"Unsupported RAG version: {VERSION}"
    )


# ==========================================
# LOAD DATA
# ==========================================

print(f"Loading RAG dataset: {VERSION}")

with open(
    CHUNKS_FILE,
    "r",
    encoding="utf-8"
) as file:

    chunks = json.load(file)

index = faiss.read_index(str(INDEX_FILE))


# ==========================================
# VALIDATION
# ==========================================

if not chunks:

    raise ValueError("No chunks available.")

if index.ntotal != len(chunks):

    raise ValueError(
        "FAISS index and chunk count mismatch."
    )

for position, chunk in enumerate(chunks):

    if chunk["id"] != position:

        raise ValueError(
            "Chunk IDs are not sequential."
        )

if index.d != 384:

    raise ValueError(
        "Unexpected FAISS dimensions."
    )


# ==========================================
# LOAD EMBEDDING MODEL
# ==========================================

model = SentenceTransformer(
    MODEL_NAME,
    device="cpu"
)

model.max_seq_length = 512

if model.get_sentence_embedding_dimension() != index.d:

    raise ValueError(
        "Embedding model and index mismatch."
    )

print(f"Loaded {len(chunks)} chunks.")
print(f"FAISS dimensions: {index.d}")


# ==========================================
# VECTOR SEARCH
# ==========================================

def search(question, top_k=5):

    question = question.strip()

    if not question or top_k <= 0:

        return []

    top_k = min(top_k, len(chunks))

    query_embedding = model.encode(

        [QUERY_PREFIX + question],

        normalize_embeddings=True,

        convert_to_numpy=True,

        show_progress_bar=False

    )

    query_embedding = np.ascontiguousarray(
        query_embedding,
        dtype=np.float32
    )

    scores, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for score, chunk_id in zip(
        scores[0],
        indices[0]
    ):

        if chunk_id < 0:

            continue

        result = chunks[int(chunk_id)].copy()

        result["score"] = float(score)

        result["vector_score"] = float(score)

        results.append(result)

    return results


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    import time

    question = input("Question: ")

    start = time.perf_counter()

    results = search(question)

    for result in results:

        print("\nBook:", result["book"])

        print("Page:", result["page"])

        print("Score:", result["score"])

        print(result["text"][:500])

    print(
        "\nSearch time:",
        round(time.perf_counter() - start, 3),
        "seconds"
    )