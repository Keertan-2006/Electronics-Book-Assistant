import faiss
import numpy as np

# Load saved embeddings
embeddings = np.load("data/embeddings.npy")

# Convert to FAISS-compatible format
embeddings = embeddings.astype("float32")

# Get the number of dimensions
dimension = embeddings.shape[1]

# Create FAISS index
index = faiss.IndexFlatIP(dimension)

# Add embeddings to index
index.add(embeddings)

# Save index
faiss.write_index(index, "data/faiss.index")

print("FAISS index created successfully!")
print("Dimensions:", dimension)
print("Total vectors:", index.ntotal)