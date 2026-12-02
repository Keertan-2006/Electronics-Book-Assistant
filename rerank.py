from sentence_transformers import CrossEncoder
from hybrid_search import hybrid_search

# Load the reranking model
model = CrossEncoder("BAAI/bge-reranker-base")


def rerank_search(question, top_k=5):

    # Step 1: Retrieve up to 15 candidates
    candidates = hybrid_search(
        question, top_k=15
    )

    if not candidates:
        return []

    # Step 2: Create question-chunk pairs
    pairs = [
        [question, chunk["text"]]
        for chunk in candidates
    ]

    # Step 3: Calculate relevance scores
    scores = model.predict(pairs)

    # Step 4: Store reranking scores
    for chunk, score in zip(candidates, scores):

        chunk["rerank_score"] = float(score)

    # Step 5: Sort by relevance
    ranked_results = sorted(
        candidates,
        key=lambda chunk: chunk["rerank_score"],
        reverse=True
    )

    # Step 6: Return the best 5 chunks
    return ranked_results[:top_k]


if __name__ == "__main__":

    while True:

        question = input("\nAsk a question: ")

        if question.lower() == "exit":
            break

        results = rerank_search(question)

        for i, result in enumerate(results):

            print(f"\n--- Result {i + 1} ---")
            print("Book:", result["book"])
            print("Page:", result["page"])
            print("RRF Score:", result["rrf_score"])
            print("Rerank Score:", result["rerank_score"])
            print("Text:", result["text"])