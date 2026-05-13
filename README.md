# Layout-Aware Research Paper QA System
A layout-aware Retrieval-Augmented Generation (RAG) system designed to perform high-precision semantic retrieval and grounded reasoning over dense academic research papers.

This project was built using the BERT research paper:
"BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding" (Devlin et al., 2019).

The system handles:
- Multi-column PDF layouts
- Semantic chunk retrieval
- Figure-aware context retrieval
- Grounded LLM-based question answering
- Retrieval transparency through Streamlit

## Features

- Layout-aware PDF parsing
- Multi-column reading order reconstruction
- Semantic chunking pipeline
- Dense vector retrieval using FAISS
- Grounded answer generation using Groq LLMs
- Streamlit-based inspection UI
- Retrieved source transparency
- Hallucination reduction through retrieval grounding

## Tech Stack

- Python
- PyMuPDF
- Sentence Transformers
- FAISS
- Groq API
- Streamlit
- NumPy

## Project Structure

app/
├── ingestion/
│ ├── pdf_extract.py
│ └── chunker.py
│
├── retrieval/
│ ├── embedder.py
│ ├── faiss_index.py
│ └── search.py
│
├── llm/
│ └── rag_pipeline.py
│
├── ui/
│ └── streamlit_app.py
│
data/
│ ├── structured_blocks.json
│ ├── chunks.json
│ ├── embeddings.npy
│ ├── metadata.json
│ └── faiss_index.bin
│
├── STRATEGY.md
├── README.md
└── requirements.txt

## Installation & Setup

### 1. Clone Repository

```bash
git clone <your_repo_url>
cd <repo_name>

pip install -r requirements.txt
GROQ_API_KEY=your_api_key_here

streamlit run app/ui/streamlit_app.py


---

# IMPORTANT

DO NOT include your actual API key.

---

# STEP 8 — Add Example Questions

Add:

```markdown id="jlwm198"
## Example Questions

- Explain masked language modeling.
- Compare BERT Base and BERT Large.
- How does BERT construct input embeddings?
- Explain next sentence prediction.
- What is shown in Figure 2?

## Demo Video

Demo link will be added here.