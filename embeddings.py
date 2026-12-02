import json
import time
from pathlib import Path

import numpy as np

from sentence_transformers import SentenceTransformer


# ==========================================
# CONFIGURATION
# ==========================================

DATA_DIR = Path("data")

INPUT_FILE = DATA_DIR / "chunks_v2.json"

OUTPUT_FILE = DATA_DIR / "embeddings_v2.npy"

REPORT_FILE = (
    DATA_DIR / "reports" / "embeddings_v2_report.json"
)

MODEL_NAME = "BAAI/bge-small-en-v1.5"

BATCH_SIZE = 32

DEVICE = "cpu"

EXPECTED_DIMENSION = 384


# ==========================================
# MAIN
# ==========================================

def main():

    start = time.perf_counter()

    if not INPUT_FILE.exists():

        raise FileNotFoundError(INPUT_FILE)

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    if not chunks:

        raise ValueError("No chunks found.")

    for index, chunk in enumerate(chunks):

        if chunk["id"] != index:

            raise ValueError(
                "Chunk IDs are not sequential."
            )

    texts = [
        chunk["embedding_text"]
        for chunk in chunks
    ]

    print(f"Total chunks: {len(texts)}")

    print(f"Loading model: {MODEL_NAME}")

    model = SentenceTransformer(
        MODEL_NAME,
        device=DEVICE
    )

    model.max_seq_length = 512

    print("Validating token lengths...")

    lengths = [
        len(
            model.tokenizer.encode(
                text,
                add_special_tokens=True
            )
        )
        for text in texts
    ]

    if max(lengths) > model.max_seq_length:

        raise ValueError(
            "Embedding input exceeds model limit."
        )

    print(
        f"Maximum input tokens: {max(lengths)}"
    )

    print("\nGenerating embeddings...\n")

    embedding_start = time.perf_counter()

    embeddings = model.encode(

        texts,

        batch_size=BATCH_SIZE,

        show_progress_bar=True,

        normalize_embeddings=True,

        convert_to_numpy=True

    )

    embeddings = np.ascontiguousarray(
        embeddings,
        dtype=np.float32
    )

    embedding_time = (
        time.perf_counter() - embedding_start
    )

    expected_shape = (
        len(chunks),
        EXPECTED_DIMENSION
    )

    if embeddings.shape != expected_shape:

        raise ValueError(
            f"Unexpected shape: {embeddings.shape}"
        )

    if not np.isfinite(embeddings).all():

        raise ValueError(
            "Invalid embedding values detected."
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
            "Embeddings are not normalized."
        )

    np.save(
        OUTPUT_FILE,
        embeddings
    )

    report = {

        "model": MODEL_NAME,

        "device": DEVICE,

        "total_embeddings": len(embeddings),

        "dimensions": embeddings.shape[1],

        "dtype": str(embeddings.dtype),

        "normalized": True,

        "maximum_input_tokens": max(lengths),

        "batch_size": BATCH_SIZE,

        "embedding_time_seconds": round(
            embedding_time,
            2
        ),

        "embeddings_per_second": round(
            len(embeddings) / embedding_time,
            2
        ),

        "file_size_mib": round(
            OUTPUT_FILE.stat().st_size
            / (1024 ** 2),
            3
        ),

        "total_time_seconds": round(
            time.perf_counter() - start,
            2
        )

    }

    REPORT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        REPORT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=2
        )

    print("\nEMBEDDINGS COMPLETE\n")

    print(json.dumps(report, indent=2))

    print(f"\nSaved: {OUTPUT_FILE}")


if __name__ == "__main__":

    main()