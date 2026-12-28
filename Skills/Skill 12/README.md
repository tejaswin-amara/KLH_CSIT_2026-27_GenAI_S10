<div align="center">

# 📝 Skill 12 — Generation Defaults & ADR-001
### `25CS2207E` · Module II: Foundations of Generative Models

![Session](https://img.shields.io/badge/Session-12-6366f1?style=for-the-badge)
![CO](https://img.shields.io/badge/Outcome-CO2-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Implementation-Pending-f59e0b?style=for-the-badge)

<p><em>Turn measured decoding results into explicit, reviewable generation defaults and a concise architecture decision record.</em></p>

---

[🎯 Experiment](#-experiment-overview) • [📋 Decision Record](#-adr-001-structure) • [📦 Deliverables](#-deliverables)

</div>

## 🎯 Experiment Overview

Use the Skill 11 sampling results to choose default generation parameters for the target application. The choice should balance answer quality, consistency, latency and operational constraints. Record the decision, alternatives and consequences in `ADR-001`.

> [!WARNING]
> This folder currently contains only a placeholder. No benchmark analysis or ADR has been committed yet.

## 🧭 Learning Objectives

- Translate empirical decoding results into production defaults.
- Distinguish task-specific settings from universal model settings.
- Document alternatives and trade-offs rather than recording only the chosen values.
- Define conditions that should trigger a future review of the decision.

## 📋 ADR-001 Structure

The completed decision record should contain:

1. **Title and status** — Generation defaults for the application.
2. **Context** — Model, task, evaluation set and operational constraints.
3. **Decision** — Selected temperature, top-(k), top-(p), token limit and stop conditions.
4. **Evidence** — Relevant Skill 11 metrics and representative outputs.
5. **Alternatives considered** — Other configurations and why they were not selected.
6. **Consequences** — Expected benefits, limitations and monitoring requirements.
7. **Revisit triggers** — Model change, evaluation regression, cost/latency shift or new task class.

Do not invent benchmark values. Link each selected setting to an observed run and retain the evaluation configuration.

## 📁 Folder Contents

No ADR or experiment artifact is present yet. Add `ADR-001.md` and supporting evidence when the analysis is complete.

## 📦 Deliverables

- [ ] Evidence-backed generation defaults.
- [ ] `ADR-001.md` with alternatives and consequences.
- [ ] Updated baseline configuration for later course labs.
- [ ] Release `v0.2` evidence referenced by the course roadmap.

## 🎓 Course Alignment

**CO2 · BTL 4 (Analyse)** — Select generation defaults from measured evidence and author Architecture Decision Record `ADR-001`. Course reference: [main syllabus](../../README.md#-40-hands-on-skilling-labs), Lab 12.
