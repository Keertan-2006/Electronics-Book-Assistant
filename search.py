import json
import faiss
from sentence_transformers import SentenceTransformer

MODEL_NAME = "BAAI/bge-small-en-v1.5"

QUERY_PREFIX = (
    "Represent this sentence for searching relevant passages: "
)

with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

index = faiss.read_index("data/faiss.index")

model = SentenceTransformer(MODEL_NAME, device="cpu")

if index.ntotal != len(chunks):
    raise ValueError("FAISS index and chunk count mismatch")

if index.d != model.get_sentence_embedding_dimension():
    raise ValueError("Embedding dimension mismatch")


def search(question, top_k=5):

    if not question.strip() or top_k <= 0:
        return []

    query_embedding = model.encode(
        [QUERY_PREFIX + question],
        normalize_embeddings=True
    ).astype("float32")

    scores, indices = index.search(
        query_embedding,
        min(top_k, index.ntotal)
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx < 0:
            continue

        chunk = chunks[idx].copy()
        chunk["score"] = float(score)

        results.append(chunk)

    return results


if __name__ == "__main__":

    question = input("Ask a question: ")

    for result in search(question):
        print(
            result["book"],
            result["page"],
            round(result["score"], 4)
        )
        print(result["text"], "\n")