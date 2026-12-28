<div align="center">

# 🗂️ Skill 15 — Chroma Vector Index & HNSW Benchmark
### `25CS2207E` · Module III: Embeddings & Vector Stores — RAG

![Session](https://img.shields.io/badge/Session-15-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO3-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Implementation-Pending-f59e0b?style=for-the-badge)

<p><em>Index document embeddings in Chroma and measure the recall–latency trade-off of approximate nearest-neighbour retrieval.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [⚙️ Benchmark](#️-benchmark-design) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Generate embeddings for the chunks produced by the ingestion pipeline, store vectors and metadata in Chroma, and benchmark HNSW approximate nearest-neighbour search. Compare retrieval recall against query latency under controlled index and query settings.

> [!WARNING]
> This folder currently contains only a placeholder. No Chroma collection, embedding index or benchmark results have been committed yet.

## 🧭 Learning Objectives

- Create and persist a Chroma collection with embeddings and metadata.
- Understand approximate nearest-neighbour retrieval with HNSW.
- Measure recall against an exact or trusted reference result.
- Record query latency across representative queries.
- Explain the quality/latency trade-off when tuning index parameters.

## ⚙️ Benchmark Design

1. Reuse a fixed corpus and query set from the preceding ingestion/retrieval labs.
2. Generate embeddings with a documented model and preprocessing configuration.
3. Store chunk IDs, text and source metadata with vectors in Chroma.
4. Produce reference nearest-neighbour results for recall measurement.
5. Run HNSW queries across selected index/search settings.
6. Record recall, latency percentiles, index size and configuration.
7. Keep hardware, warm-up and repeat-count details constant across comparisons.

Report recall and latency together. A faster index is not necessarily better if it loses relevant neighbours; a high-recall configuration may be unsuitable if its latency or memory footprint exceeds the application budget.

## 📁 Folder Contents

No implementation files are present yet. Add the indexing script/notebook, Chroma configuration, benchmark query set and result report here.

## 📦 Deliverables

- [ ] Chroma collection populated with document embeddings.
- [ ] Reproducible HNSW benchmark.
- [ ] Recall-versus-query-latency table or plot.
- [ ] Documented index parameters, embedding model and hardware.
- [ ] Evidence-backed index configuration for the next RAG lab.

## 🎓 Course Alignment

**CO3 · BTL 6 (Create)** — Index embeddings in Chroma and benchmark HNSW recall against query latency. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 15.
