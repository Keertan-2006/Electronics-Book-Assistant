from search import search
from bm25_search import keyword_search


def hybrid_search(question, top_k=5):

    # Retrieve candidates from both search engines
    vector_results = search(question, top_k=15)

    keyword_results = keyword_search(
        question, top_k=15
    )

    k = 60

    combined = {}

    # Combine results using RRF
    for results in [vector_results, keyword_results]:

        for rank, chunk in enumerate(results, start=1):

            chunk_id = chunk["id"]

            if chunk_id not in combined:

                combined[chunk_id] = chunk.copy()
                combined[chunk_id]["rrf_score"] = 0

            combined[chunk_id]["rrf_score"] += (
                1 / (k + rank)
            )

    # Sort by combined score
    ranked_results = sorted(
        combined.values(),
        key=lambda chunk: chunk["rrf_score"],
        reverse=True
    )

    return ranked_results[:top_k]


if __name__ == "__main__":

    while True:

        question = input("\nAsk a question: ")

        if question.lower() == "exit":
            break

        results = hybrid_search(question)

        for i, result in enumerate(results):

            print(f"\n--- Result {i + 1} ---")
            print("Book:", result["book"])
            print("Page:", result["page"])
            print("RRF Score:", result["rrf_score"])
            print("Text:", result["text"])