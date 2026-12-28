<div align="center">

# 💰 Skill 05 — LLM Feature Cost & Rate-Limit Budgeting
### `25CS2207E` · Module I: Generative AI & Tokenization

![Session](https://img.shields.io/badge/Session-05-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO1-10b981?style=for-the-badge)
![Notebook](https://img.shields.io/badge/Format-Jupyter_Notebook-f59e0b?style=for-the-badge)

<p><em>Estimate model spend and request capacity before implementation, using explicit assumptions for usage, token volume and provider pricing.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [▶️ Run](#️-execution) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

This notebook implements a configurable cost-budgeting exercise. It reads configuration values, validates numeric inputs, applies usage assumptions and evaluates estimated spend against configured limits. The notebook is intended to turn product usage assumptions into an auditable feature budget.

## 🧭 Learning Objectives

- Translate daily active users and requests per user into request volume.
- Estimate input and output token consumption separately.
- Convert per-million-token pricing into an estimated monthly cost.
- Compare expected usage against budget and rate-limit constraints.
- Keep pricing and usage assumptions configurable instead of embedding them in calculations.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `Gen_AI_Week_5.ipynb` | Python notebook containing configuration parsing, validation and cost/budget calculations. |
| `.gitkeep` | Directory tracking placeholder. |

## 🛠️ Technology Stack

- Python 3
- Jupyter / Google Colab
- `python-dotenv` for environment-based configuration
- Standard-library dataclasses, typing and `unittest`

## ▶️ Execution

1. Open `Gen_AI_Week_5.ipynb` in Jupyter or Google Colab.
2. Install `python-dotenv` if it is not already available.
3. Review the input defaults and environment variables before running the calculations.
4. Execute the notebook cells in order.
5. Change one assumption at a time and compare the resulting budget and limit status.

The notebook uses a fixed 30-day month as a simplifying assumption. For billing-calendar accuracy, replace that assumption with the actual billing period.

## 🔍 Calculation Checklist

A complete feature estimate should make the following inputs visible:

- Daily active users and requests per user.
- Average input and output tokens per request.
- Input and output price per million tokens.
- Monthly days and expected growth/headroom.
- Provider request-per-minute and token-per-minute limits.

Do not treat an estimate as an invoice: provider pricing, caching, retries, model choice and actual token usage can change the final amount.

## 📦 Deliverables

- [x] Configurable calculation notebook.
- [ ] Completed feature budget sheet with documented workload assumptions.
- [ ] Rate-limit capacity calculation and safety margin.
- [ ] Sensitivity comparison for low, expected and peak usage.

## 🎓 Course Alignment

**CO1 · BTL 3 (Apply)** — Model token cost and rate-limit budgets for a feature before building it. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 05.
