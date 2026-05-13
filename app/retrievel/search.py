import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("data/faiss_index.bin")
with open("data/metadata.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)

query = input("Enter your question: ")
query_vector = model.encode(query)
query_vector = np.array([query_vector]).astype("float32")    
k = 3
distances, indices = index.search(query_vector, k)

for idx in indices[0]:

    result = metadata[idx]

    print("\n====================")
    print(f"Page: {result['page']}")
    print(f"Column: {result['column']}")
    print(f"Text:\n{result['text'][:1000]}")