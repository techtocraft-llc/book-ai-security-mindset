# Chapter 09 — Two-Stage Shield

## Objective

Design and run a layered, two-stage guardrail orchestrator combining deterministic Stage 1 input filtering with Stage 2 output inspection and fail-closed fallback handling.

> **Tools evolve, principles hold.** Specific classifier models and guardrail libraries evolve. The core principle—defense in depth with independent, layered controls—remains durable.

## Contents

- `two_stage_shield.py` — `TwoStageShield` orchestrator chaining Stage 1 filtering, model execution placeholder, and Stage 2 validation (`CANARY-ACME-8819`)
- `assets/ch09_fig01_two_stage_shield.md` — Two-stage shield architecture diagram

## How to Run Locally

From the repository root:

```bash
# Note: use `python` instead of `python3` if that is how Python is aliased on your system
python3 chapters/ch09-two-stage-shield/two_stage_shield.py
```
