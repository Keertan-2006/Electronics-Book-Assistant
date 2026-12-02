# Electronics Book Assistant (EBA)

A textbook-grounded RAG application for DC electrical circuits and semiconductor devices, developed for the EDIO–SVCE Internship Challenge. EBA combines hybrid retrieval, textbook citations and SymPy-verified numerical calculations in a Streamlit interface.

## Quick Start — Prebuilt Knowledge Base

The repository is intended to include the prebuilt V2 chunks, embeddings and FAISS index. No original PDFs or preprocessing are required for normal use when these artifacts are present.

### 1. Clone and install

Python 3.13 was used during development. Commands below target Windows CMD.

```cmd
git clone https://github.com/Keertan-2006/Electronics-Book-Assistant.git
cd Electronics-Book-Assistant
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pip check
```

### 2. Configure environment


GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
MIN_RELEVANCE=0.1
RAG_VERSION=v2


### 3. Launch the application

```cmd
python -m streamlit run app.py
```

The first launch downloads the pretrained retrieval models if they are not cached.
## Highlights

- Two textbooks, 859 PDF pages and 1,419 indexed chunks.
- Local PDF extraction, semantic search, BM25 and cross-encoder reranking.
- 32 registered electronics formulas and multi-step numerical verification.
- Textbook title and PDF page citations, relevance filtering and performance metrics.
- **100% Hit@5 on a 15-question benchmark**, compared with 86.67% for vector-only retrieval.

## System Architecture

### Offline — Knowledge base construction

```mermaid
flowchart TD
    A["Electronics Textbooks"] --> B["PyMuPDF4LLM"]
    A --> C["Marker"]
    B --> D["Extraction Consolidation"]
    C --> D
    D --> E["Metadata Enrichment"]
    E --> F["Structure-Aware Chunking"]
    F --> G["BGE Embedding Model"]
    F --> H[("Chunk Corpus")]
    G --> I[("FAISS Vector Index")]

    classDef input fill:#1e3a8a,stroke:#60a5fa,color:#fff
    classDef process fill:#134e4a,stroke:#2dd4bf,color:#fff
    classDef storage fill:#581c87,stroke:#c084fc,color:#fff
    class A input
    class B,C,D,E,F,G process
    class H,I storage
```

### Online — Question answering

```mermaid
flowchart TD
    A["User Question"] --> B["Streamlit Interface"]
    B --> C["Question Analyzer"]

    subgraph Retrieval["HYBRID RETRIEVAL"]
        direction TB
        D["Semantic Search — FAISS"]
        E["Keyword Search — BM25"]
        D --> F["Reciprocal Rank Fusion"]
        E --> F
        F --> G["Top 15 Candidates"]
        G --> H["Cross-Encoder Reranker"]
        H --> I["Deduplicated Top 5"]
    end

    C --> D
    C --> E
    I --> J{"Sufficient Context?"}
    J -->|No| K["Fallback Response"]
    J -->|Yes| L["Gemini LLM"]

    subgraph Verification["NUMERICAL VERIFICATION"]
        M["SymPy Calculator"]
        N["32 Electronics Formulas"]
        N --> M
    end

    L <-->|Tool Calls| M
    L --> O["Citation Validation"]
    O --> P["Final Answer"]
    P --> Q["Answer + Sources + Metrics"]

    classDef interface fill:#1e3a8a,stroke:#60a5fa,color:#fff
    classDef retrieval fill:#134e4a,stroke:#2dd4bf,color:#fff
    classDef decision fill:#78350f,stroke:#fbbf24,color:#fff
    classDef generation fill:#581c87,stroke:#c084fc,color:#fff
    classDef output fill:#14532d,stroke:#4ade80,color:#fff
    classDef fallback fill:#7f1d1d,stroke:#f87171,color:#fff
    class A,B,C interface
    class D,E,F,G,H,I retrieval
    class J decision
    class L,M,N generation
    class O,P,Q output
    class K fallback
```

## Knowledge Sources and Technology

| Textbook (James M. Fiore) | PDF pages |
|---|---:|
| DC Electrical Circuit Analysis | 374 |
| Semiconductor Devices | 485 |

| Component | Technology |
|---|---|
| PDF processing | PyMuPDF, PyMuPDF4LLM, Marker |
| Embeddings | `BAAI/bge-small-en-v1.5` (384 dimensions) |
| Retrieval | FAISS IndexFlatIP, BM25, Reciprocal Rank Fusion |
| Reranking | `BAAI/bge-reranker-base` |
| Generation | Gemini (`gemini-3.5-flash-lite`) |
| Numerical verification | SymPy |
| Interface | Python, Streamlit |

PyMuPDF4LLM provides primary Markdown extraction; Marker selectively supplements matching equations. Uncertain equations are recorded separately. Page-level chapter and section metadata are retained. Structure-aware chunks target 350 tokens, with a maximum body size of 450 and overlap up to 50 tokens, subject to the model's 512-token limit.

Normalized embeddings enable cosine similarity via FAISS inner products. Vector and BM25 retrieval each return up to 30 candidates; RRF (constant 60) fuses them. The top 15 are reranked and deduplicated to return up to five passages. A configurable relevance threshold (0.1) gates generation. Gemini uses retrieved passages and, when appropriate, calls the SymPy calculator with registered formulas.

## Baseline vs Improved Results

All methods were tested on the same V2 corpus and 15 questions. Hit@5 measures whether an annotated supporting PDF page appears in the first five chunks. MRR@5 measures the reciprocal rank of the first hit, averaged across questions. Latency excludes initial model loading.

| Retrieval method | Hits | Hit@5 | MRR@5 | Mean latency |
|---|---:|---:|---:|---:|
| Vector only (baseline) | 13/15 | 86.67% | 0.7833 | 0.017 s |
| BM25 only | 12/15 | 80.00% | 0.5800 | 0.006 s |
| Hybrid RRF | 14/15 | 93.33% | 0.8056 | 0.023 s |
| **Hybrid + Cross-Encoder (improved)** | **15/15** | **100.00%** | 0.7444 | 3.295 s |

**Hit@5 improvement: +13.33 percentage points.** Hybrid retrieval recovered Q14, and reranking recovered Q05. Reranking improved coverage but increased CPU latency and reduced MRR relative to the baseline. The 100% result applies only to this page-level benchmark, not overall answer accuracy.

| Component | Recorded result |
|---|---|
| Calculator suite | PASS |
| Question analyzer suite | PASS |
| End-to-end RAG checks | 6/6 |

The end-to-end results were recorded before the final answer-formatting refinement; retrieval was unchanged.

## Optional — Rebuild the Knowledge Base

Obtain the challenge textbooks and place them in the `data/` directory, retaining these filenames:

- `Fiore_DC_Electrical_Circuit_Analysis.pdf`
- `Fiore_Semiconductor_Devices.pdf`

Set `TEST_MODE = False` in the extraction, consolidation and metadata scripts wherever applicable. Run in order:

```cmd
python extract.py
python extract_marker.py
python consolidate_extraction.py
python add_metadata.py
python chunk.py
python embeddings.py
python build_index.py
```

The first run downloads pretrained models and can take considerable time on CPU. Original PDFs are excluded from the repository. Generated V2 artifacts are intended to be included, subject to redistribution permission. The final runtime artifacts are `data/chunks_v2.json` and `data/faiss_v2.index`.

## Evaluation

```cmd
python evaluate.py
python evaluate.py --rag
```

The first command runs local component and retrieval tests without Gemini calls. The second also runs end-to-end checks using Gemini. Reports are saved to `data/reports/evaluation_v2.json` and `data/reports/evaluation_v2.md`.

## Repository Guide

| Files | Purpose |
|---|---|
| `extract.py`, `extract_marker.py`, `compare_extraction.py` | PDF extraction and comparison |
| `consolidate_extraction.py`, `add_metadata.py`, `chunk.py` | Corpus preparation |
| `embeddings.py`, `build_index.py` | Vector index construction |
| `search.py`, `bm25_search.py`, `hybrid_search.py`, `rerank.py` | Retrieval pipeline |
| `formula_registry.py`, `calculator.py`, `question_analyzer.py` | Numerical tools and classification |
| `rag.py`, `app.py` | Answer generation and interface |
| `evaluate.py` | Automated evaluation |
| `data/extracted/`, `data/processed/` | Intermediate V2 processing outputs |
| `data/chunks_v2.json`, `data/faiss_v2.index` | Required runtime knowledge base |
| `data/embeddings_v2.npy` | Saved embeddings for rebuilding |
| `data/reports/` | Processing and evaluation evidence |

## Example Questions

- **Theory:** Explain Thévenin's theorem.
- **Numerical:** Calculate the current through a 2 kΩ resistor connected to 12 V. Expected: **6 mA**.
- **Multi-step:** A Zener regulator has a 12 V supply, 5.1 V Zener diode, 1 kΩ series resistor and 2 mA load current. Calculate Zener current and power. Expected: **4.9 mA and 24.99 mW**, assuming regulation.
- **Out-of-domain:** Who won the FIFA World Cup in 2022? Expected: insufficient-context response.

## Limitations

- Small, page-level benchmark; supporting page annotations may not cover every valid passage.
- Complex equations and circuit diagrams may not extract perfectly; no full visual circuit interpretation.
- SymPy verifies the selected equations and inputs, not physical model selection or unit conversion.
- Citation checks validate identifiers, not semantic support; Gemini may omit citations or misformat equations.
- Reranking adds CPU latency; the relevance threshold is not comprehensively calibrated.
- Generation requires internet connectivity and Gemini API access.

## Acknowledgements

James M. Fiore for the reference textbooks, EDIO and SVCE for the challenge, and the open-source libraries and pretrained models used in this project.
