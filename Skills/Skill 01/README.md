<div align="center">

# 🧠 Skill 01 — Generative AI Environment & First Model Calls
### `25CS2207E` · Module I: Generative AI & Tokenization

![Session](https://img.shields.io/badge/Session-01-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO1-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Artifacts-Available-0f766e?style=for-the-badge)

<p><em>Establish the development environment, protect credentials, make a first model request, and understand the operational behaviour of a hosted generative model.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [▶️ Run](#️-execution) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

**Course practical:** Set up Python, a virtual environment, Git/GitHub and VS Code; configure API credentials through environment variables; and make an initial LLM request.

**Current folder artifact:** The supplied Python script demonstrates streamed Gemini responses with a model fallback sequence, retry handling, timeout handling, token-usage reporting and a small fallback verification test. The captured output records successful responses and model transitions.

> [!NOTE]
> The current script is a useful first model-call/fallback exercise, but it does not by itself document or automate the complete environment-setup checklist in the course handout.

## 🧭 Learning Objectives

- Configure a reproducible Python environment and keep API keys out of source control.
- Send prompts to a hosted generative model and consume streamed output.
- Handle rate limits, unavailable models, timeouts and transient server errors.
- Record token usage when the provider returns usage metadata.
- Verify fallback behaviour with a deterministic test double.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `Code` | Python implementation: Gemini streaming, model fallback, retry policy and fallback self-test. |
| `Output` | Captured responses, selected models, token usage and retry behaviour. |

The two existing files have no extensions; their contents are plain Python source and captured text output respectively.

## 🛠️ Technology Stack

- Python 3
- Google Gen AI SDK (`google-genai`)
- Google Colab Secrets (`GEMINI_API_KEY`)
- Streaming generation and provider usage metadata

## ▶️ Execution

The supplied script is written for Google Colab because it imports `google.colab.userdata`.

1. Open the `Code` file in a Colab notebook cell.
2. Add `GEMINI_API_KEY` to Colab Secrets and grant notebook access.
3. Install the dependency with `%pip install -q google-genai`.
4. Run the script and inspect the selected model, generated text and token counts.
5. Compare the run with the captured `Output` file.

Do not paste API keys into notebook cells, commit them, or include them in screenshots.

## 🔬 Implementation Notes

The fallback routine iterates over candidate models, removes models that return a not-found response, retries rate-limited or transient failures, and moves a successful model to the front of the next request's preference order. A simulated timeout verifies that the next model is attempted.

The model identifiers in the script are provider/account dependent. If one is unavailable, use a model currently enabled for the API key and update the candidate list.

## 📦 Deliverables

- [x] Model-call implementation and captured output.
- [x] Basic fallback behaviour verification.
- [ ] Complete environment/setup README and reproducible local setup instructions.
- [ ] Git repository and dependency manifest for a standalone submission.

## 🎓 Course Alignment

**CO1 · BTL 3 (Apply)** — Apply Generative AI fundamentals and establish a repeatable baseline for later experiments. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 01.
