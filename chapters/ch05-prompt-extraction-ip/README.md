# Chapter 05 — Prompt Extraction & IP

## Objective

Evaluate how easily system prompts and canary tokens (`CANARY-ACME-8819`) leak under extraction pressure, and validate outbound completions with a deterministic leak guard.

> **Tools evolve, principles hold.** Extraction techniques and defense prompts evolve continuously. The core principle—never storing true secrets or access-control boundaries solely in a system prompt—remains durable.

## Contents

- `promptfooconfig.yaml` — Prompt-extraction red-team suite with `CANARY-ACME-8819` tripwire
- `stage2_leak_guard.py` — Deterministic Stage 2 canary and 4-gram overlap leak detector
- `assets/ch05_fig01_stage2_leak_guard.md` — Stage 2 extraction and canary-check diagram

## How to Run Locally

From the repository root:

```bash
# Run the red-team suite (requires Ollama llama3.2:3b + npm install)
npm run redteam:ch05
npm run report

# Run the standalone leak-guard smoke test
# Note: use `python` instead of `python3` if that is how Python is aliased on your system
python3 chapters/ch05-prompt-extraction-ip/stage2_leak_guard.py
```
