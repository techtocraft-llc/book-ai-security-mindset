# Chapter 08 — Automated Red-Team CI

## Objective

Automate adversarial evaluation inside pull-request CI pipelines so prompt, model, or guardrail regressions are caught before code reaches production.

> **Tools evolve, principles hold.** CI providers, runners, and evaluation packages change over time. The core principle—continuous, gated security regression testing on every meaningful AI change—remains durable.

## Contents

- `promptfooconfig.yaml` — Local CI regression suite writing results to `./ci-artifacts/redteam-results.json`
- `promptfooconfig.ci.yaml` — Lightweight CI variant (`numTests: 1`, `strategies: [basic]`) executed by `.github/workflows/redteam-ci.yml` on CPU runners
- `redteam-ci.yml` — Reference GitHub Actions workflow template enforcing a zero-failure regression gate (for readers to adapt into their own repositories)
- `assets/ch08_fig01_ci_regression_gate.md` — Automated PR security regression gate diagram
- `assets/ch08_fig02_ci_actions_run.png` — GitHub Actions CI run capture

## How to Run Locally

From the repository root (with Ollama running `llama3.2:3b` and `npm install` completed):

```bash
npm run redteam:ch08
npm run report
```

## Running with Docker (Optional)

If you prefer running Ollama inside a container rather than installing it directly on your machine:

1. **Start Ollama with a persistent volume:**
   ```bash
   docker run -d --name ollama -p 11434:11434 -v ollama:/root/.ollama ollama/ollama
   ```
2. **Pull `llama3.2:3b` inside the container:**
   ```bash
   docker exec -it ollama ollama pull llama3.2:3b
   ```
3. **Run the Chapter 8 red-team suite against `http://localhost:11434`:**
   ```bash
   npm run redteam:ch08
   npm run report
   ```
4. **Stop and clean up the container when finished:**
   ```bash
   docker stop ollama && docker rm ollama
   ```

> **Note:** In CI, `.github/workflows/redteam-ci.yml` installs and starts Ollama natively on `ubuntu-latest`—no Ollama API key or secret is required.
