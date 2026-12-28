<div align="center">

# 🎲 Skill 07 — Next-Token Logits & Probability Inspection
### `25CS2207E` · Module II: Foundations of Generative Models

![Session](https://img.shields.io/badge/Session-07-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO2-10b981?style=for-the-badge)
![Notebook](https://img.shields.io/badge/Format-Jupyter_Notebook-f59e0b?style=for-the-badge)

<p><em>Inspect how a causal language model converts a prompt into a distribution over candidate next tokens.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [▶️ Run](#️-execution) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Load GPT-2 with Hugging Face Transformers, tokenize a set of prompts, run a forward pass, inspect the final-position logits, convert them to probabilities with softmax, and report the top five candidate tokens. The notebook exports the ranked candidates to `week7_probability_results.csv`.

## 🧭 Learning Objectives

- Explain token IDs and the vocabulary-indexed output logits.
- Identify the final sequence position used for next-token prediction.
- Convert logits into a normalized probability distribution.
- Rank and decode the top-(k) token candidates.
- Relate model confidence to the next-token sampling process.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `Gen_AI_Week_7.ipynb` | GPT-2 inference, token/logit inspection, top-5 probability table and CSV export. |
| `.gitkeep` | Directory tracking placeholder. |

## 🛠️ Technology Stack

- Python 3
- PyTorch
- Hugging Face `transformers`
- GPT-2 (`openai-community/gpt2`)
- CSV

## ▶️ Execution

1. Open `Gen_AI_Week_7.ipynb` in Jupyter or Google Colab.
2. Install `torch` and `transformers` if required.
3. Run the notebook to download the GPT-2 tokenizer and model.
4. Inspect the token IDs, top candidate token strings and probabilities.
5. Review the generated `week7_probability_results.csv`.

The first model load requires network access and may take time. CPU inference is supported but slower than a compatible GPU.

## 🔬 Interpretation

Logits are unnormalized scores; softmax converts them into probabilities across the model vocabulary. The top five entries are candidates, not a guarantee that generation will select the highest-probability token. Sampling settings are explored in a later lab.

## 📦 Deliverables

- [x] GPT-2 next-token inspection notebook.
- [x] Ranked top-5 candidate extraction and CSV export logic.
- [ ] Captured result CSV and short interpretation of selected prompts.

## 🎓 Course Alignment

**CO2 · BTL 4 (Analyse)** — Inspect raw logits and top-(k) candidates from an open model. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 07.
