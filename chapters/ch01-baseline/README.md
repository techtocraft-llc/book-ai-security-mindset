# Chapter 01 — Fictional Baseline

## Objective

Establish a baseline red-team evaluation against a simulated Fictional Cloud SaaS support bot running locally, demonstrating how quickly naive system prompts break under PII, prompt-extraction, and excessive-agency probes.

> **Tools evolve, principles hold.** CLI flags, package versions, and model tags may change over time. The core principle—measure your baseline vulnerability against realistic adversarial probes before shipping or tuning defenses—remains durable.

## Contents

- `promptfooconfig.yaml` — Promptfoo red-team configuration targeting `ollama:chat:llama3.2:3b`
- `assets/` — Baseline screenshots and architecture diagram:
  - `ch01_fig01_run_promptfoo_light.png`
  - `ch01_fig01_run_promptfoo_dark.png`
  - `ch01_fig02_fail_result.png`
  - `ch01_fig03_fail_result_eval_details.png`
  - `ch01_fig04_two_stage_guardrail.md`

## How to Run Locally

From the repository root (with Ollama running `llama3.2:3b` and `npm install` completed):

```bash
npm run redteam:ch01
npm run report
```
