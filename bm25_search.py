import re
import unicodedata
import numpy as np
from rank_bm25 import BM25Okapi
from search import chunks


def tokenize(text):

    # Preserve distinction before normalization
    text = text.replace("Ω", "ohm")
    text = text.replace("Ω", "ohm")
    text = text.replace("ω", "angularfrequency")

    text = unicodedata.normalize("NFKC", text)

    text = text.lower()

    text = text.replace("μ", "u")
    text = text.replace("µ", "u")

    # Separate numbers from units
    text = re.sub(
        r"(?<=\d)(?=[a-z])",
        " ",
        text
    )

    return re.findall(r"\w+", text)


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