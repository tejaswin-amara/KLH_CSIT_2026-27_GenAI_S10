<div align="center">

# 🧭 Skill 13 — Sparse vs. Dense Embedding Benchmark
### `25CS2207E` · Module III: Embeddings & Vector Stores — RAG

![Session](https://img.shields.io/badge/Session-13-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO3-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Implementation-Pending-f59e0b?style=for-the-badge)

<p><em>Benchmark lexical and semantic retrieval approaches on the same course-material query set.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📐 Methods](#-methods-to-compare) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Compare dense sentence embeddings from `sentence-transformers` against sparse lexical retrieval using TF-IDF and BM25. Use course-material documents and a fixed query set to determine which method retrieves relevant passages most effectively.

> [!WARNING]
> This folder currently contains only a placeholder. No corpus, retrieval implementation or benchmark results have been committed yet.

## 🧭 Learning Objectives

- Explain sparse lexical vectors and dense semantic embeddings.
- Build comparable indexes over the same document corpus.
- Evaluate retrieval results using relevance judgments.
- Compare retrieval quality, indexing cost and query latency.
- Identify queries where lexical matching or semantic similarity is more useful.

## 📐 Methods to Compare

| Method | Representation | Main behaviour |
| :--- | :--- | :--- |
| TF-IDF | Sparse term-weight vectors | Weights terms by local frequency and corpus rarity. |
| BM25 | Sparse probabilistic ranking | Ranks documents using term frequency, inverse document frequency and length normalization. |
| Sentence Transformers | Dense embedding vectors | Retrieves by semantic similarity in embedding space. |

Use the same corpus, preprocessing policy, query set and relevance labels for all three methods. Record model/version details for the dense encoder.

## 📁 Folder Contents

No implementation files are present yet. Add corpus/query data, retrieval code, evaluation output and dependency metadata here.

## 📦 Deliverables

- [ ] Course-material query and relevance set.
- [ ] TF-IDF, BM25 and sentence-transformers implementations.
- [ ] Ranked retrieval results for each method.
- [ ] Comparison report covering quality, latency and index size.

## 🎓 Course Alignment

**CO3 · BTL 6 (Create)** — Benchmark `sentence-transformers` against TF-IDF and BM25 on course-material queries. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 13.
