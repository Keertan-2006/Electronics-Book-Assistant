from search import search

from bm25_search import bm25_search


# ==========================================
# CONFIGURATION
# ==========================================

RRF_K = 60

VECTOR_WEIGHT = 1.0

BM25_WEIGHT = 1.0

CANDIDATE_K = 30


# ==========================================
# HYBRID SEARCH
# ==========================================

def hybrid_search(

    question,

    top_k=15,

    candidate_k=CANDIDATE_K

):

    if not question.strip() or top_k <= 0:

        return []

    vector_results = search(

        question,

        top_k=candidate_k

    )

    keyword_results = bm25_search(

        question,

        top_k=candidate_k

    )

    combined = {}


    # ======================================
    # ADD VECTOR RESULTS
    # ======================================

    for rank, result in enumerate(

        vector_results,

        start=1

    ):

        chunk_id = result["id"]

        if chunk_id not in combined:

            combined[chunk_id] = result.copy()

            combined[chunk_id]["rrf_score"] = 0.0

        record = combined[chunk_id]

        record["vector_rank"] = rank

        record["vector_score"] = result["score"]

        record["rrf_score"] += (

            VECTOR_WEIGHT / (RRF_K + rank)

        )


    # ======================================
    # ADD BM25 RESULTS
    # ======================================

    for rank, result in enumerate(

        keyword_results,

        start=1

    ):

        chunk_id = result["id"]

        if chunk_id not in combined:

            combined[chunk_id] = result.copy()

            combined[chunk_id]["rrf_score"] = 0.0

        record = combined[chunk_id]

        record["bm25_rank"] = rank

        record["bm25_score"] = result["score"]

        record["rrf_score"] += (

            BM25_WEIGHT / (RRF_K + rank)

        )


    # ======================================
    # FINAL RANKING
    # ======================================

    results = sorted(

        combined.values(),

        key=lambda item: item["rrf_score"],

        reverse=True

    )

    for result in results:

        result["score"] = result["rrf_score"]

    return results[:top_k]


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    question = input("Question: ")

    results = hybrid_search(question)

    for rank, result in enumerate(

        results,

        start=1

    ):

        print("\nRank:", rank)

        print("Book:", result["book"])

        print("Page:", result["page"])

        print("RRF score:", result["rrf_score"])

        print("Vector rank:", result.get("vector_rank"))

        print("BM25 rank:", result.get("bm25_rank"))

        print(result["text"][:400])