<div align="center">

# 📥 Skill 14 — Document Ingestion & Chunking Pipeline
### `25CS2207E` · Module III: Embeddings & Vector Stores — RAG

![Session](https://img.shields.io/badge/Session-14-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO3-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Implementation-Pending-f59e0b?style=for-the-badge)

<p><em>Build a traceable ingestion pipeline that converts source documents into clean, metadata-rich chunks ready for embedding and retrieval.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [🔄 Pipeline](#-pipeline-stages) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Implement a document ingestion pipeline that loads course materials, extracts and cleans text, attaches source metadata, splits documents into overlapping chunks and stores the resulting records in MongoDB.

> [!WARNING]
> This folder currently contains only a placeholder. No ingestion code, source corpus or MongoDB collection definition has been committed yet.

## 🧭 Learning Objectives

- Load supported source documents and preserve source identity.
- Normalize text without destroying meaningful structure.
- Attach metadata needed for traceability and filtering.
- Chunk documents with configurable size and overlap.
- Persist source documents and chunk records in MongoDB.
- Validate ingestion counts and detect empty or duplicate chunks.

## 🔄 Pipeline Stages

```text
Source files
    |
Document loading / extraction
    |
Text cleaning and normalization
    |
Metadata enrichment
    |
Chunking + overlap
    |
MongoDB persistence
    |
Ingestion validation report
```

Each chunk should retain a stable document ID, source filename, page/section where available, chunk index and ingestion timestamp. Keep chunk size and overlap configurable; do not assume one setting is optimal for every document type.

## 📁 Folder Contents

No implementation files are present yet. Add the ingestion module, configuration, sample metadata and validation output here.

## 📦 Deliverables

- [ ] Document loader and text-cleaning pipeline.
- [ ] Metadata schema and chunking implementation.
- [ ] MongoDB collection with ingested chunk records.
- [ ] Validation report covering counts, duplicates and empty chunks.
- [ ] Documented chunk-size/overlap choices.

## 🎓 Course Alignment

**CO3 · BTL 6 (Create)** — Build the document ingestion pipeline: load, clean, add metadata, chunk with overlap and store in MongoDB. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 14.
