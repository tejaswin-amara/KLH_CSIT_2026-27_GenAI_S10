<div align="center">

# 🎛️ Skill 11 — Decoding Strategy & Sampling Sweep
### `25CS2207E` · Module II: Foundations of Generative Models

![Session](https://img.shields.io/badge/Session-11-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO2-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Implementation-Pending-f59e0b?style=for-the-badge)

<p><em>Measure how temperature, top-k and top-p change generation diversity, repeatability and failure modes.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [🧱 Procedure](#-experimental-procedure) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Run a controlled decoding sweep over the course Golden Question Set. Keep the model and prompts fixed while varying temperature, top-(k) and top-(p), then classify observed failures using a consistent taxonomy.

> [!WARNING]
> This folder currently contains only a placeholder. No sampling notebook, scripts or result tables have been committed yet.

## 🧭 Learning Objectives

- Explain greedy decoding, temperature scaling, top-(k) and nucleus (top-(p)) sampling.
- Separate changes in randomness from changes in model capability.
- Compare outputs against the same golden prompts.
- Identify repetition, irrelevance, contradiction, hallucination and incomplete-answer failures.
- Record configuration and random seeds so runs can be reproduced.

## 🧱 Experimental Procedure

1. Select one model and freeze the prompt set.
2. Establish a deterministic baseline.
3. Define a small parameter grid for temperature, top-(k) and top-(p).
4. Run each configuration on the same prompts; record the full generation settings.
5. Score outputs and label failure modes.
6. Compare quality, diversity and latency without changing multiple uncontrolled variables.

## 📁 Folder Contents

No experiment files are present yet. Add the notebook/script, configuration table and exported results here when the lab is implemented.

## 📦 Deliverables

- [ ] Sampling sweep notebook or script.
- [ ] Configuration matrix and reproducibility metadata.
- [ ] Golden-set outputs for every tested configuration.
- [ ] Failure taxonomy with representative examples.

## 🎓 Course Alignment

**CO2 · BTL 4 (Analyse)** — Execute a sampling sweep over temperature, top-(k) and top-(p), then build a failure taxonomy. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 11.
