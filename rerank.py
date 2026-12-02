import re
import time
import numpy as np

from sentence_transformers import CrossEncoder

from hybrid_search import hybrid_search


# ==========================================
# CONFIGURATION
# ==========================================

MODEL_NAME = "BAAI/bge-reranker-base"

DEVICE = "cpu"

CANDIDATE_K = 15

FINAL_K = 5

BATCH_SIZE = 8

DUPLICATE_THRESHOLD = 0.80

SHINGLE_SIZE = 5


# ==========================================
# LOAD RERANKER ONCE
# ==========================================

print("Loading Cross-Encoder reranker...")

reranker = CrossEncoder(

    MODEL_NAME,

    device=DEVICE,

    max_length=512

)

print("Reranker ready.")


# ==========================================
# DUPLICATE DETECTION
# ==========================================

def create_shingles(text):

    words = re.findall(

        r"\w+",

        text.lower()

    )

    if len(words) < SHINGLE_SIZE:

        return set(words)

    return {

        tuple(words[i:i + SHINGLE_SIZE])

        for i in range(

            len(words) - SHINGLE_SIZE + 1

        )

    }


def overlap_similarity(first, second):

    if not first or not second:

        return 0.0

    intersection = len(

        first.intersection(second)

    )

    return intersection / min(

        len(first),

        len(second)

    )


# ==========================================
# REMOVE DUPLICATE PASSAGES
# ==========================================

def remove_duplicates(results, top_k):

    selected = []

    selected_shingles = []

    for result in results:

        shingles = create_shingles(

            result["text"]

        )

        duplicate = any(

            overlap_similarity(

                shingles,

                previous

            ) >= DUPLICATE_THRESHOLD

            for previous in selected_shingles

        )

        if duplicate:

            continue

        selected.append(result)

        selected_shingles.append(shingles)

        if len(selected) >= top_k:

            break

    return selected


# ==========================================
# RERANK SEARCH
# ==========================================

def rerank_search(

    question,

    top_k=FINAL_K,

    candidate_k=CANDIDATE_K

):

    if not question.strip() or top_k <= 0:

        return []

    candidates = hybrid_search(

        question,

        top_k=candidate_k

    )

    if not candidates:

        return []

    pairs = [

        (

            question,

            candidate.get(

                "embedding_text",

                candidate["text"]

            )

        )

        for candidate in candidates

    ]

    scores = reranker.predict(

        pairs,

        batch_size=BATCH_SIZE,

        show_progress_bar=False

    )

    scores = np.asarray(scores).reshape(-1)

    if len(scores) != len(candidates):

        raise ValueError(

            "Unexpected reranker output shape."

        )

    if not np.isfinite(scores).all():

        raise ValueError(

            "Invalid reranker scores."

        )

    results = []

    for candidate, score in zip(

        candidates,

        scores

    ):

        result = candidate.copy()

        result["rerank_score"] = float(score)

        results.append(result)

    results.sort(

        key=lambda item: item["rerank_score"],

        reverse=True

    )

    results = remove_duplicates(

        results,

        top_k

    )

    return results


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    question = input("Question: ")

    start = time.perf_counter()

    results = rerank_search(question)

    for rank, result in enumerate(

        results,

        start=1

    ):

        print("\nRank:", rank)

        print("Book:", result["book"])

        print("Page:", result["page"])

        print(

            "RRF score:",

            result.get("rrf_score")

        )

        print(

            "Rerank score:",

            result["rerank_score"]

        )

        print(result["text"][:600])

    print(

        "\nRetrieval time:",

        round(time.perf_counter() - start, 3),

        "seconds"

    )