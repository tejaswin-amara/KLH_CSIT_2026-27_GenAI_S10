<div align="center">

# 🔎 Skill 09 — Visualising Transformer Attention Heads
### `25CS2207E` · Module II: Foundations of Generative Models

![Session](https://img.shields.io/badge/Session-09-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO2-10b981?style=for-the-badge)
![Models](https://img.shields.io/badge/Models-BERT_·_GPT--2-0f766e?style=for-the-badge)

<p><em>Extract attention tensors from pretrained encoder and decoder models and visualise token-to-token attention patterns.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [▶️ Run](#️-execution) • [🧠 Interpretation](#-interpretation) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

The notebook loads BERT and GPT-2 with attention outputs enabled, tokenizes a shared sentence, extracts attention weights and plots a selected layer/head as heatmaps. It cleans common tokenizer markers for more readable axes and places the encoder and decoder visualisations side by side.

## 🧭 Learning Objectives

- Request attention tensors from Hugging Face model outputs.
- Interpret the batch, head, query-position and key-position dimensions.
- Map token IDs back to readable token strings.
- Compare bidirectional encoder attention with causal decoder attention.
- Read heatmaps without treating attention weights as a complete explanation of model reasoning.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `Gen_AI_Week_9.ipynb` | Attention extraction and BERT/GPT-2 heatmap comparison. |
| `image_2026-12-28_093328010.png` | Supporting image/screenshot stored with the experiment. |
| `.gitkeep` | Directory tracking placeholder. |

## 🛠️ Technology Stack

- Python 3
- PyTorch and NumPy
- Hugging Face `transformers`
- Matplotlib and Seaborn
- BERT (`bert-base-uncased`) and GPT-2

## ▶️ Execution

Install the notebook dependencies:

```bash
pip install torch numpy matplotlib seaborn transformers
```

Open `Gen_AI_Week_9.ipynb` and run the cells in order. The notebook downloads the pretrained models and computes attention in eager mode. Model downloads require network access; CPU execution may be slow.

## 🧠 Interpretation

Rows represent query tokens and columns represent key tokens. A cell's value indicates the attention weight assigned by a query position to a key position for the selected head. BERT can attend bidirectionally, while GPT-2's causal mask restricts attention to current and previous positions.

Attention visualisations are diagnostic views of one component of a model; they should not be interpreted as a complete or causal explanation of model decisions.

## 📦 Deliverables

- [x] BERT and GPT-2 attention extraction.
- [x] Token-aligned heatmap comparison.
- [x] Supporting image artifact.
- [ ] Systematic comparison across multiple layers and heads with documented observations.

## 🎓 Course Alignment

**CO2 · BTL 4 (Analyse)** — Extract and visualise real attention head weights in BERT and GPT-2. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 09.
