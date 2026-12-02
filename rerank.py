import time
from sentence_transformers import CrossEncoder
from hybrid_search import hybrid_search

MODEL_NAME = "BAAI/bge-reranker-base"

model = CrossEncoder(
    MODEL_NAME,
    device="cpu"
)


def rerank_search(question, top_k=5):

    candidates = hybrid_search(
        question,
        top_k=15
    )

    if not candidates:
        return []

    pairs = [
        [question, chunk["text"]]
        for chunk in candidates
    ]

    scores = model.predict(
        pairs,
        batch_size=8,
        show_progress_bar=False
    )

    for chunk, score in zip(candidates, scores):

        chunk["rerank_score"] = float(score)

    ranked_results = sorted(
        candidates,
        key=lambda chunk: chunk["rerank_score"],
        reverse=True
    )

    return ranked_results[:top_k]


if __name__ == "__main__":

    while True:

        question = input("\nAsk a question: ")

        if question.lower() == "exit":
            break

        start = time.perf_counter()

        results = rerank_search(question)

        elapsed = time.perf_counter() - start

        for i, result in enumerate(results, start=1):

            print(f"\n--- Result {i} ---")

            print("Book:", result["book"])
            print("Page:", result["page"])
            print("RRF Score:", result["rrf_score"])
            print("Rerank Score:", result["rerank_score"])
            print("Text:", result["text"])

        print(
            "\nRetrieval time:",
            round(elapsed, 2),
            "seconds"
        )