┌────────────────────────────────────────────┐
│                USER (Browser)             │
└──────────────────────┬─────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────┐
│              Streamlit UI                 │
│  - File Upload                            │
│  - Chat Window                            │
│  - Spinner (Thinking...)                  │
└──────────────────────┬─────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────┐
│           Document Processing Layer       │
│  - PyPDFLoader                            │
│  - Text Splitter (Chunking)               │
└──────────────────────┬─────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────┐
│           Embedding Layer                 │
│  - OllamaEmbeddings                       │
│  - llama3 embedding model                 │
└──────────────────────┬─────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────┐
│            Vector Store Layer             │
│  - FAISS (In-Memory DB)                   │
│  - Similarity Search (Top-K Retrieval)    │
└──────────────────────┬─────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────┐
│             LLM Inference Layer           │
│  - Ollama Service                         │
│  - Llama3 Model                           │
│  - Prompt Construction (Context + Q)      │
└──────────────────────┬─────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────┐
│                Response                   │
│  - Answer returned to Streamlit UI        │
└────────────────────────────────────────────┘