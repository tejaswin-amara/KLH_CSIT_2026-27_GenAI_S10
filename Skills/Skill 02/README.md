<div align="center">

# 🔌 Skill 02 — Provider-Agnostic LLM Client
### `25CS2207E` · Module I: Generative AI & Tokenization

![Session](https://img.shields.io/badge/Session-02-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO1-10b981?style=for-the-badge)
![Notebook](https://img.shields.io/badge/Format-Jupyter_Notebook-f59e0b?style=for-the-badge)

<p><em>Build one application-facing interface that can route prompts to a hosted Gemini model or a local Ollama model.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [▶️ Run](#️-execution) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Implement a provider abstraction so application code does not depend directly on a single LLM vendor. The notebook installs Ollama, starts its local service, pulls `llama3.2`, configures Gemini credentials, writes a reusable client module, and exercises both providers through a common interface.

## 🧭 Learning Objectives

- Define a common provider contract with an abstract base class.
- Implement hosted and local inference adapters.
- Load secrets from environment configuration rather than hard-coding them.
- Separate provider selection from application logic.
- Test client behaviour using a fake provider without making a network request.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `Week 2.ipynb` | End-to-end Colab notebook: Ollama setup, Gemini setup, client implementation, CLI entry point and unit test. |
| `temp` | Existing one-byte placeholder; not part of the client implementation. |

The notebook writes `requirements.txt`, `llm_client.py`, `main.py` and `test_client.py` into its working directory when executed.

## 🛠️ Technology Stack

- Python, Jupyter / Google Colab
- Google Gen AI SDK
- Ollama and `llama3.2`
- `requests`, `python-dotenv`, `pytest` / `unittest`

## ▶️ Execution

1. Open `Week 2.ipynb` in Google Colab or a compatible Jupyter environment.
2. Run the setup cells to install Ollama and start `ollama serve`.
3. Pull the local model with `ollama pull llama3.2`.
4. Add `GEMINI_API_KEY` through Colab Secrets or a local `.env` file.
5. Run the cells that create `llm_client.py`, `main.py` and `test_client.py`.
6. Execute `python -m pytest test_client.py -v` and run the CLI with `python main.py`.

A local Ollama server is required for the Ollama option. A valid Gemini API key is required for the Gemini option. Keep `.env` out of version control.

## 🧩 Architecture

```text
CLI / Application
       |
   LLMClient
       |
  LLMProvider contract
    /          \
Gemini       Ollama
(hosted)     (local)
```

The application calls `LLMClient.generate(prompt)`; the selected adapter handles provider-specific request and response details.

## 📦 Deliverables

- [x] Common provider interface and two provider adapters in the notebook.
- [x] CLI provider selection.
- [x] Fake-provider unit test.
- [ ] Standalone generated source files committed beside the notebook.
- [ ] Explicit timeout/retry and structured usage/cost logging for both adapters.

## 🎓 Course Alignment

**CO1 · BTL 3 (Apply)** — Build a provider-agnostic client over a hosted API and a local model. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 02.
