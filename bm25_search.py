import json
import re
import numpy as np
from rank_bm25 import BM25Okapi

# Load chunks
with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)


# Convert text into individual words
def tokenize(text):
    return re.findall(r"\w+", text.lower())


# Tokenize all chunks
tokenized_chunks = [
    tokenize(chunk["text"])
    for chunk in chunks
]

# Create BM25 index
bm25 = BM25Okapi(tokenized_chunks)


def keyword_search(question, top_k=5):

    # Tokenize the question
    tokens = tokenize(question)

    # Calculate BM25 scores
    scores = bm25.get_scores(tokens)

    # Sort scores in descending order
    indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for idx in indices:

        if scores[idx] <= 0:
            continue

        chunk = chunks[idx].copy()
        chunk["score"] = float(scores[idx])

        results.append(chunk)

    return results


if __name__ == "__main__":

    while True:

        question = input("\nAsk a question: ")

        if question.lower() == "exit":
            break

        results = keyword_search(question)

        for i, result in enumerate(results):

            print(f"\n--- Result {i + 1} ---")
            print("Book:", result["book"])
            print("Page:", result["page"])
            print("Score:", round(result["score"], 4))
            print("Text:", result["text"])