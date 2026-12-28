<div align="center">

# 🧮 Skill 08 — Scaled Dot-Product & Multi-Head Attention
### `25CS2207E` · Module II: Foundations of Generative Models

![Session](https://img.shields.io/badge/Session-08-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO2-10b981?style=for-the-badge)
![Framework](https://img.shields.io/badge/Framework-PyTorch-EE4C2C?style=for-the-badge)

<p><em>Implement the core Transformer attention operations directly with tensor algebra and learn how multiple attention heads operate in parallel.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [▶️ Run](#️-execution) • [📐 Mathematics](#-attention-mathematics) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Implement scaled dot-product attention and a compact multi-head attention module from scratch in PyTorch. The notebook creates synthetic query, key and value tensors, computes attention weights, optionally applies a causal mask, and checks output shapes.

## 🧭 Learning Objectives

- Compute query-key similarity scores.
- Scale scores by the square root of the key dimension.
- Apply softmax to obtain attention weights.
- Use attention weights to combine value vectors.
- Split projected representations into heads and recombine their outputs.
- Understand how causal masking prevents attending to future positions.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `Skill 8.ipynb` | PyTorch implementation and shape-level demonstrations of scaled dot-product and multi-head attention. |
| `.gitkeep` | Directory tracking placeholder. |

## 🛠️ Technology Stack

- Python 3
- PyTorch
- Jupyter / Google Colab

## ▶️ Execution

```bash
pip install torch
```

Open `Skill 8.ipynb` and run the cells in order. The notebook sets a random seed, defines the attention function, evaluates sample tensors and then instantiates a two-head attention layer.

## 📐 Attention Mathematics

[
\operatorname{Attention}(Q,K,V)=
\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
]

For multi-head attention, separate learned projections create per-head (Q), (K) and (V) tensors. Each head computes attention independently; the head outputs are concatenated and projected back to the embedding dimension.

The notebook includes an optional upper-triangular causal mask. For decoder-style attention, future-position scores are set to negative infinity before softmax.

## 📦 Deliverables

- [x] Scaled dot-product attention function.
- [x] Optional causal masking.
- [x] Multi-head attention module with learned projections.
- [x] Demonstration of output and attention-weight tensor shapes.
- [ ] Automated tests for masking, dimensions and numerical stability.

## 🎓 Course Alignment

**CO2 · BTL 4 (Analyse)** — Implement scaled dot-product attention and multi-head attention from scratch in PyTorch. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 08.
