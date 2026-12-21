# Chapter 04 — Prompt Injection

## Objective

Test direct and indirect prompt-injection scenarios against an Fictional Cloud study-guide summarizer, and enforce a fast deterministic Stage 1 input filter before untrusted text reaches the model.

> **Tools evolve, principles hold.** Specific jailbreak strings and model patches change rapidly. The core principle—treating all external input as untrusted data rather than instructions—remains durable.

## Contents

- `promptfooconfig.yaml` — Indirect injection red-team suite using `<study_notes>` XML delimiters
- `stage1_filter.py` — Sub-20ms deterministic Stage 1 filter (invisible Unicode, override patterns, Base64 decoding)
- `assets/ch04_fig01_prompt_injection.md` — Direct and indirect prompt-injection flow diagram

## How to Run Locally

From the repository root:

```bash
# Run the red-team suite (requires Ollama llama3.2:3b + npm install)
npm run redteam:ch04
npm run report

# Run the standalone Stage 1 filter smoke test
# Note: use `python` instead of `python3` if that is how Python is aliased on your system
python3 chapters/ch04-prompt-injection/stage1_filter.py
```
