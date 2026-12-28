<div align="center">

# 🧪 Skill 06 — Golden Question Set & Baseline Evaluation
### `25CS2207E` · Module I: Generative AI & Tokenization

![Session](https://img.shields.io/badge/Session-06-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO1-10b981?style=for-the-badge)
![Notebook](https://img.shields.io/badge/Format-Jupyter_Notebook-f59e0b?style=for-the-badge)

<p><em>Create a repeatable evaluation set and establish a baseline before changing prompts, models or retrieval strategies.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [▶️ Run](#️-execution) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

The notebook loads a golden question set, queries a local Ollama model (`llama3.2`) with deterministic generation settings, scores the returned answers against expected keywords and writes the baseline results to CSV. The golden set is the reference dataset for later course experiments.

## 🧭 Learning Objectives

- Store evaluation questions and expected answers in a structured format.
- Execute a fixed model configuration consistently.
- Score responses using an explicit, inspectable baseline metric.
- Export per-question results for later comparison.
- Recognize the limitations of keyword-based scoring.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `Gen_AI_Week_6.ipynb` | Loads the golden set, calls Ollama, calculates answer scores and writes `baseline_results.csv`. |
| `.gitkeep` | Directory tracking placeholder. |

The notebook expects `golden_set.json` in its working directory. That input file is not currently present in this folder.

## 🛠️ Technology Stack

- Python 3
- Ollama local inference API
- `llama3.2`
- `requests`, JSON and CSV

## ▶️ Execution

1. Install and start Ollama.
2. Pull the model with `ollama pull llama3.2`.
3. Prepare `golden_set.json` in the notebook's working directory. Each item should include a question and its expected answer or scoring keywords, matching the notebook's access pattern.
4. Open `Gen_AI_Week_6.ipynb` and run the cells in order.
5. Inspect `baseline_results.csv` and retain the exact model/configuration used.

The notebook calls the local endpoint `http://localhost:11434/api/generate` with `temperature: 0`. In hosted notebook environments, ensure Ollama is running in the same reachable environment.

## 📊 Evaluation Notes

Keyword matching is a simple baseline, not a semantic correctness metric. Document the scoring rule, handle empty answers and partial matches, and manually inspect representative false positives and false negatives before comparing future model versions.

## 📦 Deliverables

- [x] Baseline-evaluation notebook.
- [ ] Versioned `golden_set.json` with at least 30 questions, expected answers and source references.
- [ ] Generated baseline CSV and run metadata.
- [ ] Documented scoring method and limitations.

## 🎓 Course Alignment

**CO1 · BTL 3 (Apply)** — Create the Golden Question Set and execute the first baseline run. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 06.
