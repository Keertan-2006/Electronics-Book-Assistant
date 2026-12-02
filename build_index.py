import json
from pathlib import Path

import faiss
import numpy as np


DATA_DIR = Path("data")

CHUNKS_FILE = DATA_DIR / "chunks_v2.json"

EMBEDDINGS_FILE = DATA_DIR / "embeddings_v2.npy"

INDEX_FILE = DATA_DIR / "faiss_v2.index"


def main():

    with open(
        CHUNKS_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    embeddings = np.load(
        EMBEDDINGS_FILE,
        allow_pickle=False
    )

    embeddings = np.ascontiguousarray(
        embeddings,
        dtype=np.float32
    )

    if not chunks:

        raise ValueError("No chunks found.")

    if embeddings.shape != (len(chunks), 384):

        raise ValueError(
            "Chunk and embedding shape mismatch."
        )

    if not np.isfinite(embeddings).all():

        raise ValueError(
            "Invalid embedding values."
        )

    for index, chunk in enumerate(chunks):

        if chunk["id"] != index:

            raise ValueError(
                "Invalid chunk ID sequence."
            )

    norms = np.linalg.norm(
        embeddings,
        axis=1
    )

    if not np.allclose(
        norms,
        1.0,
        atol=1e-4
    ):

        raise ValueError(
            "Embeddings must be normalized."
        )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    faiss.write_index(
        index,
        str(INDEX_FILE)
    )

    print("\nFAISS INDEX COMPLETE\n")

    print(f"Index type: IndexFlatIP")

    print(f"Dimensions: {index.d}")

    print(f"Total vectors: {index.ntotal}")

    print(
        f"Index size: "
        f"{INDEX_FILE.stat().st_size / 1024**2:.3f} MiB"
    )

    print(f"Saved: {INDEX_FILE}")


if __name__ == "__main__":

    main()