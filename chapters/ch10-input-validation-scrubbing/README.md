# Chapter 10 — Input Validation & Scrubbing

## Objective

Build deterministic input-hygiene gates that enforce length limits, strip invisible Unicode, block override/Base64 payloads, redact secrets, and wrap untrusted text in XML delimiters.

> **Tools evolve, principles hold.** Regex packs, NER models, and proxy tools change over time. The core principle—minimizing sensitive data exposure and validating input structure at the boundary—remains durable.

## Contents

- `stage1_validator.py` — `Stage1Validator` enforcing bounds, Unicode cleanup, override/Base64 detection, secret redaction, and XML wrapping
- `assets/ch10_fig01_stage1_filter.md` — Stage 1 validation and scrubbing flow diagram

## How to Run Locally

From the repository root:

```bash
# Note: use `python` instead of `python3` if that is how Python is aliased on your system
python3 chapters/ch10-input-validation-scrubbing/stage1_validator.py
```
