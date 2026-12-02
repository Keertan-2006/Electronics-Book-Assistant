import re
import unicodedata
import numpy as np
from rank_bm25 import BM25Okapi
from search import chunks


def tokenize(text):

    text = unicodedata.normalize("NFKC", text)

    text = text.lower()

    text = text.replace("ω", "ohm")
    text = text.replace("μ", "u")

    # Separate numbers from units
    text = re.sub(
        r"(?<=\d)(?=[a-z])",
        " ",
        text
    )

    return re.findall(r"\w+", text)


tokenized_chunks = [
    tokenize(chunk["text"])
    for chunk in chunks
]

bm25 = BM25Okapi(tokenized_chunks)


def keyword_search(question, top_k=5):

    tokens = tokenize(question)

    if not tokens or top_k <= 0:
        return []

    scores = bm25.get_scores(tokens)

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

    question = input("Ask a question: ")

    for result in keyword_search(question):
        print(
            result["book"],
            result["page"],
            round(result["score"], 4)
        )
        print(result["text"], "\n")