import json

CHUNK_SIZE = 200
OVERLAP = 40

with open("data/pages.json", "r", encoding="utf-8") as file:
    pages = json.load(file)

chunks = []

for page in pages:

    words = page["text"].split()

    for start in range(0, len(words), CHUNK_SIZE - OVERLAP):

        end = start + CHUNK_SIZE

        chunk_text = " ".join(words[start:end])

        chunk_data = {
            "id": len(chunks),
            "book": page["book"],
            "page": page["page"],
            "text": chunk_text
        }

        chunks.append(chunk_data)

        if end >= len(words):
            break

with open("data/chunks.json", "w", encoding="utf-8") as file:
    json.dump(chunks, file, indent=4, ensure_ascii=False)

print("Chunking completed!")
print("Total chunks:", len(chunks))