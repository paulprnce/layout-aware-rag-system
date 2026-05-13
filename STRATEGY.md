# Layout-Aware Research Paper QA System

## Objective

The objective of this project was to design a layout-aware Retrieval-Augmented Generation (RAG) backend capable of performing semantic retrieval and grounded reasoning over a dense academic research paper.

The system was specifically optimized to handle:
- Multi-column reading order
- Context-preserving chunk retrieval
- Figure-aware semantic understanding
- High-precision stateless question answering
- Retrieval transparency and explainability

## System Architecture

The pipeline consists of the following stages:

1. PDF Ingestion
2. Layout-Aware Block Extraction
3. Semantic Chunking
4. Embedding Generation
5. FAISS Vector Indexing
6. Semantic Retrieval
7. LLM-based Grounded Answer Generation
8. Streamlit Inspection Interface

## Technologies Used

- Python
- PyMuPDF (fitz)
- Sentence Transformers
- FAISS
- Groq API
- Streamlit
- NumPy

## Discovery & Fix Log

### Problem 1: Multi-Column Reading Order

Initial extraction using standard PDF loaders produced broken reading order because the paper uses a two-column academic layout.

#### Fix
A custom layout-aware extraction pipeline was implemented using PyMuPDF block coordinates (`x`, `y`). Blocks were classified into LEFT and RIGHT columns and sorted top-to-bottom within each column.

---

### Problem 2: Duplicate Text Blocks

During extraction, duplicate blocks appeared repeatedly in the parsed output.

#### Fix
A deduplication mechanism using `(x, y, text)` tuples was implemented to filter repeated blocks before serialization.

---

### Problem 3: Oversized Semantic Chunks

Initial chunking grouped entire columns into large chunks, reducing retrieval precision and producing shallow answers.

#### Fix
A chunk refinement strategy based on character-length thresholds was introduced. This produced semantically focused chunks better suited for embedding and retrieval.

## Design Decisions

### Why PyMuPDF Was Selected

PyMuPDF was selected because it exposes low-level PDF layout metadata including block coordinates. This enabled custom layout-aware parsing required for multi-column academic papers.

Compared to standard text loaders, coordinate-level extraction provided significantly better control over reading order reconstruction and context preservation.

---

### Why Sentence Transformers Were Used

The `all-MiniLM-L6-v2` embedding model was selected because it provides strong semantic retrieval performance while remaining lightweight and fast for local inference.

The model performed well for:
- Technical semantic similarity
- Architectural concept retrieval
- Cross-section retrieval
- Figure-related contextual retrieval

---

### Why FAISS Was Used

FAISS was used as the vector retrieval engine because it enables efficient dense vector similarity search with low latency.

For this assignment:
- Retrieval speed was excellent
- Local indexing avoided external dependencies
- Integration with NumPy embeddings was simple and reliable

---

### Why Retrieval-Augmented Generation (RAG) Was Used

A RAG architecture was selected to reduce hallucinations and improve factual grounding.

Instead of relying entirely on the LLM's internal memory, the system retrieves semantically relevant document chunks and injects them into the prompt context before answer generation.

This improves:
- Answer precision
- Traceability
- Explainability
- Faithfulness to source material

---

### Why Smaller Semantic Chunks Improved Performance

Initial chunking strategies produced overly large context blocks, which diluted semantic meaning during embedding generation.

After refining chunks into smaller semantic units (~700–1000 characters), retrieval precision improved significantly. This resulted in:
- More relevant retrieval
- Better answer detail
- Improved multi-hop synthesis
- Reduced irrelevant context noise


## Quality Assurance Strategy

To evaluate retrieval reliability and answer quality, the following QA strategies were considered:

### 1. Retrieval Relevance Testing

A benchmark set of technical questions was manually tested against the system.

Example query categories:
- Architectural questions
- Figure-based questions
- Numerical comparison questions
- Pre-training objective questions

Retrieved chunks were inspected to verify:
- Semantic relevance
- Reading-order correctness
- Context completeness

---

### 2. Hallucination Reduction

The prompt explicitly restricted the LLM to answer only from retrieved context.

Additionally:
- Retrieval depth was constrained
- Irrelevant chunks were minimized
- Context grounding was enforced

This reduced unsupported generations significantly.

---

### 3. Retrieval Transparency

The Streamlit interface exposes retrieved chunks and metadata directly to the user.

This enables:
- Human inspection
- Retrieval debugging
- Explainability
- Trust verification

---

### 4. Future Improvements

Potential production improvements include:
- Hybrid retrieval (BM25 + dense vectors)
- Reranking models
- OCR integration for scanned PDFs
- Table-specific parsing pipelines
- Figure caption linking
- Evaluation datasets for automated retrieval scoring