import json
import numpy as np
from sentence_transformers import SentenceTransformer

# Load our chunks
with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

# Load the pretrained embedding model
model = SentenceTransformer("BAAI/bge-small-en-v1.5")

# Extract text from each chunk
texts = [chunk["text"] for chunk in chunks]

# Convert text into embeddings
embeddings = model.encode(
    texts,
    normalize_embeddings=True,
    show_progress_bar=True
)

# Save the embeddings
np.save("data/embeddings.npy", embeddings)

print("Embeddings generated successfully!")
print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)

print("\nFirst 10 values of the first embedding:")
print(embeddings[0][:10])