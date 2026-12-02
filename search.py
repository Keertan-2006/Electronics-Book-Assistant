import json
import faiss
from sentence_transformers import SentenceTransformer

# Load original chunks
with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

# Load FAISS index
index = faiss.read_index("data/faiss.index")

# Load embedding model
model = SentenceTransformer("BAAI/bge-small-en-v1.5")


def search(question, top_k=5):

    # Convert question into embedding
    query_embedding = model.encode(
        [question],
        normalize_embeddings=True
    ).astype("float32")

    # Search for similar chunks
    scores, indices = index.search(
        query_embedding,
        min(top_k, index.ntotal)
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        chunk = chunks[idx].copy()
        chunk["score"] = float(score)

        results.append(chunk)

    return results


if __name__ == "__main__":

    while True:

        question = input("\nAsk a question: ")

        if question.lower() == "exit":
            break

        results = search(question)

        for i, result in enumerate(results):

            print(f"\n--- Result {i + 1} ---")
            print("Book:", result["book"])
            print("Page:", result["page"])
            print("Score:", round(result["score"], 4))
            print("Text:", result["text"])