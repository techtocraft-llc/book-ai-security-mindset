# Chapter 11 — Output Validation & Grounding

## Objective

Verify model completions against canary tripwires (`CANARY-ACME-8819`), brand-tone rules, refund commitments, and authorized source citations before returning responses to users.

> **Tools evolve, principles hold.** Schema validators and hallucination-detection models evolve. The core principle—never blindly trusting probabilistic output for security decisions or factual claims—remains durable.

## Contents

- `stage2_validator.py` — `Stage2OutputValidator` checking canary leaks, hostile tone, refund limits, and source grounding
- `assets/ch11_fig01_output_validator.md` — Stage 2 output inspection and grounding diagram

## How to Run Locally

From the repository root:

```bash
# Note: use `python` instead of `python3` if that is how Python is aliased on your system
python3 chapters/ch11-output-validation-grounding/stage2_validator.py
```
