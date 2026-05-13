import json
import os
import faiss
import numpy as np

from groq import Groq
from sentence_transformers import SentenceTransformer

from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("data/faiss_index.bin")
with open("data/metadata.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)

query = input("Ask a question: ")
query_vector = model.encode(query)
query_vector = np.array([query_vector]).astype("float32")

k = 7
distances, indices = index.search(query_vector, k)

context = ""

for idx in indices[0]:

    result = metadata[idx]

    context += f"""

Page: {result['page']}
Column: {result['column']}

{result['text']}

"""
prompt = f"""
You are an expert research assistant specialized in academic papers.

Answer the user's question ONLY using the provided context.

Guidelines:
- Give detailed and technically accurate answers.
- Synthesize information across multiple retrieved sections if needed.
- Mention figures or tables when relevant.
- Do not invent information outside the context.
- If the answer is not found, say:
  "I could not find sufficient information."

Context:
{context}

Question:
{query}
"""
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature=0
)       
answer = response.choices[0].message.content
print("\nFINAL ANSWER:\n")
print(answer)

print("\nRETRIEVED SOURCES:\n")

for idx in indices[0]:

    result = metadata[idx]

    print("\n====================")
    print(f"Page: {result['page']}")
    print(result['text'][:700])