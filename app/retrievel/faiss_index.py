import json
import faiss
import numpy as np
with open("data/embeddings.json", "r", encoding="utf-8") as f:
    embeddings_data = json.load(f)


vectors = [item["embedding"] for item in embeddings_data]
vectors = np.array(vectors).astype("float32")
dimension = vectors.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(vectors)
faiss.write_index(index, "data/faiss_index.bin")

with open("data/metadata.json", "w", encoding="utf-8") as f:
    json.dump(embeddings_data, f)

print(f"FAISS index created with {index.ntotal} vectors")    