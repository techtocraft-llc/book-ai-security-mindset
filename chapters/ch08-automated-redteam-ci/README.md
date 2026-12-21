# Chapter 08 — Automated Red-Team CI

## Objective

Automate adversarial evaluation inside pull-request CI pipelines so prompt, model, or guardrail regressions are caught before code reaches production.

> **Tools evolve, principles hold.** CI providers, runners, and evaluation packages change over time. The core principle—continuous, gated security regression testing on every meaningful AI change—remains durable.

## Contents

- `promptfooconfig.yaml` — CI regression suite writing results to `./ci-artifacts/redteam-results.json`
- `redteam-ci.yml` — Reference GitHub Actions workflow enforcing a zero-failure regression gate (copy into your own repository's `.github/workflows/` folder to activate; it is intentionally not active at this repo's root)
- `assets/ch08_fig01_ci_regression_gate.md` — Automated PR security regression gate diagram

## How to Run Locally

From the repository root (with Ollama running `llama3.2:3b` and `npm install` completed):

```bash
npm run redteam:ch08
npm run report
```
