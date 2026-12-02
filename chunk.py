import json
from transformers import AutoTokenizer

MODEL_NAME = "BAAI/bge-small-en-v1.5"

CHUNK_SIZE = 350
OVERLAP = 60

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

with open("data/pages.json", "r", encoding="utf-8") as file:
    pages = json.load(file)

chunks = []

for page in pages:

    text = page["text"].strip()

    if not text:
        continue

    encoded = tokenizer(
        text,
        add_special_tokens=False,
        return_offsets_mapping=True,
        truncation=False,
        verbose=False
    )

    offsets = encoded["offset_mapping"]

    chunk_number = 0

    for start in range(
        0,
        len(offsets),
        CHUNK_SIZE - OVERLAP
    ):

        end = min(start + CHUNK_SIZE, len(offsets))

        char_start = offsets[start][0]
        char_end = offsets[end - 1][1]

        chunk_text = text[char_start:char_end].strip()

        chunk_data = {
            "id": len(chunks),
            "book": page["book"],
            "filename": page["filename"],
            "page": page["page"],
            "chunk_number": chunk_number,
            "token_count": end - start,
            "text": chunk_text
        }

        chunks.append(chunk_data)

        chunk_number += 1

        if end >= len(offsets):
            break

if not chunks:
    raise ValueError("No chunks generated")

with open(
    "data/chunks.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        chunks,
        file,
        indent=4,
        ensure_ascii=False
    )

print("Chunking completed!")
print("Total pages:", len(pages))
print("Total chunks:", len(chunks))

print(
    "Average tokens per chunk:",
    round(
        sum(c["token_count"] for c in chunks)
        / len(chunks), 2
    )
)

print(
    "Maximum tokens per chunk:",
    max(c["token_count"] for c in chunks)
)