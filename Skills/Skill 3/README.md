# Week 4 Tokenizer Lab — BPE, WordPiece, SentencePiece & Gemini API

Implements and benchmarks three pretrained Hugging Face subword tokenizers (**GPT-2 BPE**, **Multilingual BERT WordPiece**, and **XLM-RoBERTa SentencePiece**) alongside the live **Gemini API** tokenizer (`gemini-4-hydrogen`) across **English**, **Telugu**, and **Hindi**.

## Repository Structure

```text
week4-tokenizer-lab/
├── week4_tokenizer_lab.ipynb        # Interactive Google Colab & local Jupyter notebook
├── tokenizer_comparison.py          # Standalone CLI script (lab-format output + summary table)
├── requirements.txt                 # Minimal dependencies
├── tests/
│   └── test_tokenizer_comparison.py # Offline unit tests for core logic & round-trip checks
├── .gitignore
└── README.md
```

## Quickstart (3 Commands)

```bash
python -m venv .venv && source .venv/bin/activate   # Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python tokenizer_comparison.py
```

### Optional: Enable Live Gemini API Benchmarking

Set `GEMINI_API_KEY` before running (or add it to Google Colab **Secrets** 🔑):

```bash
export GEMINI_API_KEY="your-api-key"
python tokenizer_comparison.py
```

If `GEMINI_API_KEY` is omitted, the Hugging Face tokenizers run normally and Gemini API calls are skipped gracefully.

## Verified Benchmark Results

| Language | Chars | Words | BPE (`gpt2`) | WordPiece (`mBERT`) | SentencePiece (`xlm-roberta-base`) | Gemini API (`gemini-4-hydrogen`, Total) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **English** | 46 | 6 | 8 *(8 content)* | 10 *(8 content)* | 10 *(8 content)* | 41 *(incl. API framing)* |
| **Telugu** | 40 | 4 | 112 *(112 content)* | 18 *(16 content)* | 14 *(12 content)* | 47 *(+6 vs. English)* |
| **Hindi** | 41 | 7 | 68 *(68 content)* | 17 *(15 content)* | 14 *(12 content)* | 46 *(+5 vs. English)* |

- **GPT-2 byte-level inflation:** 14× more tokens on Telugu (112) and 8.5× more on Hindi (68) than English (8) due to UTF-8 byte fallback.
- **Multilingual efficiency:** XLM-R uses 89.3% fewer content tokens than GPT-2 on Telugu (12 vs. 112) and 82.4% fewer on Hindi (12 vs. 68).
- **Gemini API framing probe:** Both the script and notebook measure an empty-input baseline via `count_tokens(contents="")` to separate fixed request framing overhead from net content tokens.

## Run Tests

```bash
python -m unittest discover -s tests -v
```
