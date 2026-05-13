import streamlit as st
import json
import os
import faiss
import numpy as np

from groq import Groq
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()


client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

model = SentenceTransformer("all-MiniLM-L6-v2")


index = faiss.read_index("data/faiss_index.bin")


with open("data/metadata.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)


st.title("Layout-Aware Research Paper QA System")
st.sidebar.title("System Information")
st.sidebar.write("Model: llama-3.1-8b-instant")
st.sidebar.write("Embedding Model: all-MiniLM-L6-v2")
st.sidebar.write("Vector Store: FAISS")
st.sidebar.write("Document: BERT Research Paper")

st.sidebar.subheader("Example Questions")

st.sidebar.write("- Explain masked language modeling.")
st.sidebar.write("- Compare BERT Base and BERT Large.")
st.sidebar.write("- How does BERT construct input embeddings?")
st.sidebar.write("- Explain next sentence prediction.")

st.write(
    "Ask complex questions about the BERT research paper using a layout-aware RAG pipeline."
)
query = st.text_input("Enter your question:")


if query:

    with st.spinner("Searching and generating answer..."):

        query_vector = model.encode(query)
        query_vector = np.array([query_vector]).astype("float32")
        k = 5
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
You are an expert AI research assistant specializing in NLP and transformer architectures.

Your task is to answer questions using ONLY the provided context from the research paper.

Instructions:
- Provide detailed technical explanations.
- Combine information across multiple retrieved sections.
- Mention figures or tables when relevant.
- Do not invent information outside the context.
- If insufficient information exists, say:
"I could not find sufficient information in the retrieved context."

Retrieved Context:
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
            temperature=0,
            max_tokens=700
        )

        
        answer = response.choices[0].message.content
    st.divider()    
    st.subheader("Generated Answer")
    st.write(answer)
    st.subheader("Retrieved Sources")
    st.write(f"Retrieved {k} relevant source chunks.")
    for i, idx in enumerate(indices[0]):
        result = metadata[idx]
        with st.expander(f"Source {i+1} | Page {result['page']} | Column {result['column']}"):   
                st.write(f"Similarity Score: {distances[0][i]}")
                st.write(result["text"]) 
    st.success("Answer generated successfully.")            