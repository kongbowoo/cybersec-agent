# CyberSec Knowledge Agent Lab (Chapters 26-30)

An offline, standard-library-only integration exercise connecting:

1. **Chapter 26 — Embedding:** transparent bag-of-words vectors.
2. **Chapter 27 — Vector storage:** SQLite exact search with tenant and protocol filters.
3. **Chapter 28 — RAG evidence design:** source-linked evidence records and no-model/offline operation.
4. **Chapter 29 — Hybrid retrieval:** keyword and vector rankings fused with RRF.
5. **Chapter 30 — Memory:** tenant-scoped memory with provenance and expiry.

## Run

Python 3.11+; no API key and no network access required.

```bash
cd book/examples/knowledge_agent_lab
python run_lab.py
python -m unittest -v test_run_lab
```

This lab intentionally uses bag-of-words, not a production semantic embedding model. Its corpus and telemetry are fabricated training data. It does not claim to validate a real attack or query external sources. Production integration must supply a trusted tenant identity, verified documents, a versioned multilingual embedding model, access-controlled vector storage, and evidence citation checks.
