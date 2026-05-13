import json
from sentence_transformers import SentenceTransformer
with open("data/chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)
model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings_data = []
for chunk in chunks:
    text = chunk["text"]
    embedding = model.encode(text).tolist()    
    embeddings_data.append({
    "page": chunk["page"],
    "column": chunk["column"],
    "text": text,
    "embedding": embedding
        })
with open("data/embeddings.json", "w", encoding="utf-8") as f:
    json.dump(embeddings_data, f)    
print(f"Generated embeddings for {len(embeddings_data)} chunks")    