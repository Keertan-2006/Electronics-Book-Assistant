import re
import unicodedata

from rank_bm25 import BM25Okapi

from search import chunks


# ==========================================
# ELECTRONICS TERMINOLOGY
# ==========================================

ALIASES = {

    "kirchhoff current law": "kcl",

    "kirchhoff voltage law": "kvl",

    "bipolar junction transistor": "bjt",

    "field effect transistor": "fet",

    "metal oxide semiconductor field effect transistor": "mosfet",

    "operational amplifier": "opamp",

    "light emitting diode": "led",

    "root mean square": "rms",

    "alternating current": "ac",

    "direct current": "dc",

    "peak inverse voltage": "piv",

    "power supply rejection ratio": "psrr",

    "common mode rejection ratio": "cmrr"

}


# ==========================================
# NORMALIZATION
# ==========================================

def normalize_text(text):

    text = text.replace("Ω", "ohm")

    text = text.replace("Ω", "ohm")

    text = text.replace("ω", " angularfrequency ")

    text = text.replace("µ", "u")

    text = text.replace("μ", "u")

    text = text.replace("−", "-")

    text = text.replace("–", "-")

    text = text.replace("’", "'")

    text = unicodedata.normalize(
        "NFKD",
        text
    )

    text = "".join(

        character

        for character in text

        if not unicodedata.combining(character)

    )

    text = text.lower()

    # Remove possessive endings.

    text = re.sub(
        r"\b([a-z]+)'s\b",
        r"\1",
        text
    )

    # Separate numbers and units.
    # Example: 10kohm -> 10 kohm

    text = re.sub(
        r"(?<=\d)(?=[a-z])",
        " ",
        text
    )

    # Normalize hyphenated terms.

    text = re.sub(
        r"(?<=[a-z])-(?=[a-z])",
        " ",
        text
    )

    return text


# ==========================================
# TOKENIZER
# ==========================================

def tokenize(text):

    normalized = normalize_text(text)

    tokens = re.findall(
        r"\w+",
        normalized
    )

    additional_tokens = []

    # Include compact variable names.
    # Example: v_be -> vbe

    for token in tokens:

        if "_" in token:

            additional_tokens.append(
                token.replace("_", "")
            )

    # Add abbreviations and full-form aliases.

    phrase_text = " ".join(tokens)

    token_set = set(tokens)

    for phrase, abbreviation in ALIASES.items():

        if re.search(
            rf"\b{re.escape(phrase)}\b",
            phrase_text
        ):

            additional_tokens.append(
                abbreviation
            )

        elif abbreviation in token_set:

            additional_tokens.extend(
                phrase.split()
            )

    return tokens + additional_tokens


# ==========================================
# BUILD BM25 CORPUS
# ==========================================

def build_document(chunk):

    return chunk.get(
        "embedding_text",
        chunk["text"]
    )


print("Building BM25 keyword index...")

tokenized_corpus = [

    tokenize(build_document(chunk))

    for chunk in chunks

]

bm25 = BM25Okapi(tokenized_corpus)

print("BM25 index ready.")


# ==========================================
# KEYWORD SEARCH
# ==========================================

def bm25_search(question, top_k=5):

    if top_k <= 0:

        return []

    query_tokens = tokenize(question)

    if not query_tokens:

        return []

    scores = bm25.get_scores(
        query_tokens
    )

    ranked_indices = sorted(

        range(len(scores)),

        key=lambda i: scores[i],

        reverse=True

    )

    results = []

    for chunk_id in ranked_indices:

        score = float(scores[chunk_id])

        if score <= 0:

            continue

        result = chunks[chunk_id].copy()

        result["score"] = score

        result["bm25_score"] = score

        results.append(result)

        if len(results) >= top_k:

            break

    return results


# ==========================================
# TEST
# ==========================================

if __name__ == "__main__":

    question = input("Question: ")

    print("\nQuery tokens:")

    print(tokenize(question))

    for result in bm25_search(question):

        print("\nBook:", result["book"])

        print("Page:", result["page"])

        print("Score:", result["score"])

        print(result["text"][:500])