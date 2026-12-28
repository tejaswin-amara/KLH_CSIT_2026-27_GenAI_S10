<div align="center">

# 🔤 Skill 04 — Multilingual Tokenizer Benchmark
### `25CS2207E` · Module I: Generative AI & Tokenization

![Session](https://img.shields.io/badge/Session-04-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO1-10b981?style=for-the-badge)
![Languages](https://img.shields.io/badge/Languages-English_·_Telugu_·_Hindi-0f766e?style=for-the-badge)

<p><em>Compare BPE, WordPiece and SentencePiece tokenization across English and Indian-language inputs, with an optional live Gemini token-count probe.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [▶️ Run](#️-execution) • [📈 Results](#-benchmark-results) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

This lab compares three pretrained Hugging Face tokenizers—GPT-2 byte-level BPE, multilingual BERT WordPiece and XLM-R SentencePiece—on English, Telugu and Hindi. It also supports optional Gemini API token counting to examine provider-side request framing and tokenization differences.

## 🧭 Learning Objectives

- Explain how subword tokenizers map text to token IDs.
- Compare token counts, tokens-per-word and characters-per-token.
- Identify multilingual tokenization overhead and byte-level fallback effects.
- Verify decoded text through normalized round-trip checks.
- Separate content-token counts from provider request-framing overhead.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `week4-tokenizer-lab_week4_tokenizer_lab.ipynb` | Interactive notebook for the benchmark. |
| `week4-tokenizer-lab_tokenizer_comparison.py` | Standalone comparison implementation and CLI. |
| `week4-tokenizer-lab_tests_test_tokenizer_comparison.py` | Unit tests for comparison logic and round-trip behaviour. |
| `week4-tokenizer-lab_requirements.txt` | Python dependencies. |
| `week4-tokenizer-lab.zip` | Packaged lab archive. |
| `temp` | Existing placeholder file. |

## 🛠️ Technology Stack

- Python 3.10+
- Hugging Face `transformers` and pretrained tokenizers
- GPT-2, multilingual BERT and XLM-R
- Optional Google Gen AI SDK for live token counting
- `unittest` for offline tests

## ▶️ Execution

From this folder, create and activate a virtual environment, then install the requirements:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r week4-tokenizer-lab_requirements.txt
python week4-tokenizer-lab_tokenizer_comparison.py
```

To enable the optional Gemini measurement, set `GEMINI_API_KEY` in the environment or Colab Secrets. Without the key, the Hugging Face comparisons can run independently.

Run the supplied tests with:

```bash
python -m unittest week4-tokenizer-lab_tests_test_tokenizer_comparison -v
```

## 📈 Benchmark Results

The existing lab README records the following sample measurements. Treat them as results from the documented test strings and model/tokenizer versions, not universal language-level ratios.

| Language | GPT-2 BPE | mBERT WordPiece | XLM-R SentencePiece |
| :--- | :---: | :---: | :---: |
| English | 8 | 10 | 10 |
| Telugu | 112 | 18 | 14 |
| Hindi | 68 | 17 | 14 |

The lab notes that GPT-2 byte-level tokenization inflates token counts on the tested Telugu and Hindi strings, while XLM-R is more compact for those examples. Re-run the benchmark when changing input text or tokenizer versions.

## 📦 Deliverables

- [x] Standalone tokenizer comparison script.
- [x] Interactive notebook and dependency list.
- [x] Unit-test file and packaged archive.
- [x] Sample multilingual comparison table documented above.
- [ ] Attach a fresh test-run log when reproducing the benchmark in a new environment.

## 🎓 Course Alignment

**CO1 · BTL 3 (Apply)** — Compare BPE, WordPiece and SentencePiece on English, Telugu and Hindi. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 04.
