# Chapter 03 — Laptop Red-Team Lab

## Objective

Stand up a repeatable, zero-cost local red-teaming environment on a developer laptop to safely probe prompts, models, and guardrails offline before running tests against staging or production endpoints.

> **Tools evolve, principles hold.** Local inference runtimes, CLI versions, and model names evolve. The core principle—isolating adversarial testing in a reproducible local sandbox—remains durable.

## Contents

- `promptfooconfig.yaml` — Local Fictional Cloud learning-assistant red-team suite targeting `ollama:chat:llama3.2:3b`
- `assets/ch03_fig01_laptop_lab_loop.md` — Local laptop, Promptfoo runner, and Ollama evaluation loop diagram

## How to Run Locally

From the repository root (with Ollama running `llama3.2:3b` and `npm install` completed):

```bash
npm run redteam:ch03
npm run report
```
