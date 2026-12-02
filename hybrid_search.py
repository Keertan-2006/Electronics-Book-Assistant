from search import search
from bm25_search import keyword_search

CANDIDATE_K = 30
RRF_K = 60


def hybrid_search(question, top_k=15):

    vector_results = search(
        question,
        top_k=CANDIDATE_K
    )

    keyword_results = keyword_search(
        question,
        top_k=CANDIDATE_K
    )

    combined = {}

    for results in [vector_results, keyword_results]:

        for rank, chunk in enumerate(results, start=1):

            chunk_id = chunk["id"]

            if chunk_id not in combined:

                combined[chunk_id] = chunk.copy()

                combined[chunk_id]["rrf_score"] = 0.0

            combined[chunk_id]["rrf_score"] += (
                1 / (RRF_K + rank)
            )

    ranked_results = sorted(
        combined.values(),
        key=lambda chunk: chunk["rrf_score"],
        reverse=True
    )

    return ranked_results[:top_k]


if __name__ == "__main__":

    question = input("Ask a question: ")

    for result in hybrid_search(question):
        print(
            result["book"],
            result["page"],
            round(result["rrf_score"], 6)
        )
        print(result["text"], "\n")