import json
import time
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "BAAI/bge-small-en-v1.5"
BATCH_SIZE = 32

start_time = time.perf_counter()

with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

if not chunks:
    raise ValueError("No chunks available")

model = SentenceTransformer(MODEL_NAME, device="cpu")

texts = [chunk["text"] for chunk in chunks]

# Validate token lengths
for i, text in enumerate(texts):

    tokens = model.tokenizer(
        text,
        add_special_tokens=True,
        truncation=False,
        verbose=False
    )["input_ids"]

    if len(tokens) > model.max_seq_length:
        raise ValueError(
            f"Chunk {i} exceeds model token limit"
        )

print("Token length validation passed")

# Generate embeddings
embeddings = model.encode(
    texts,
    batch_size=BATCH_SIZE,
    normalize_embeddings=True,
    show_progress_bar=True,
    convert_to_numpy=True
)

embeddings = embeddings.astype(np.float32)

# Validate embeddings
if embeddings.shape != (len(chunks), 384):
    raise ValueError("Unexpected embedding shape")

if not np.isfinite(embeddings).all():
    raise ValueError("Invalid embedding values")

# Save embeddings
np.save("data/embeddings.npy", embeddings)

elapsed = time.perf_counter() - start_time

print("\nEmbeddings generated successfully!")
print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("Data type:", embeddings.dtype)
print("Size (MB):", round(embeddings.nbytes / 1e6, 2))
print("Time taken (seconds):", round(elapsed, 2))