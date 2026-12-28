<div align="center">

# 📊 Skill 03 — LLM Usage, Latency & Cost Logging
### `25CS2207E` · Module I: Generative AI & Tokenization

![Session](https://img.shields.io/badge/Session-03-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO1-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Implementation-Pending-f59e0b?style=for-the-badge)

<p><em>Instrument model calls so every request can be measured, costed and diagnosed.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📁 Files](#-folder-contents) • [🧱 Implementation Plan](#-implementation-plan) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Build a request-logging layer around the provider-agnostic client. Each call should capture token usage, latency, model/provider identity and estimated cost, then persist the record to MongoDB. Add request timeouts and bounded retry behaviour.

> [!WARNING]
> This folder currently contains only a placeholder file. The experiment implementation and benchmark records have not yet been added.

## 🧭 Learning Objectives

- Measure end-to-end request latency with a monotonic clock.
- Capture provider-reported input and output token counts where available.
- Estimate request cost using an explicit, versioned pricing configuration.
- Persist structured request records in MongoDB.
- Handle timeouts and transient failures without creating duplicate or misleading records.

## 📁 Folder Contents

| File | Purpose |
| :--- | :--- |
| `temp` | One-byte placeholder; no executable lab implementation is present. |

## 🧱 Implementation Plan

A completed submission should include:

1. A reusable instrumentation wrapper around the Skill 02 client.
2. A request record containing timestamp, provider, model, prompt identifier, status, latency, input/output tokens, estimated cost and error category.
3. MongoDB connection configuration supplied through environment variables.
4. Timeout and bounded retry handling.
5. A sample export or query showing persisted records.

Suggested record shape:

```json
{
  "provider": "gemini",
  "model": "configured-model",
  "status": "success",
  "latency_ms": 842,
  "input_tokens": 34,
  "output_tokens": 96,
  "estimated_cost": 0.00012,
  "currency": "USD"
}
```

The values above are illustrative only; use actual provider usage metadata and current pricing when producing results.

## 📦 Deliverables

- [ ] Instrumented LLM client.
- [ ] MongoDB collection and sample call log.
- [ ] Timeout and retry tests.
- [ ] Token and cost summary with documented pricing assumptions.

## 🎓 Course Alignment

**CO1 · BTL 3 (Apply)** — Log tokens, latency and cost for every model call and add timeouts and retries. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 03.
