# Chapter 07 — Excessive Agency & Tools

## Objective

Assess risks when models propose tool calls and external actions, enforcing allowlists, session-bound tenant IDs, and dollar-cap human-in-the-loop approval gates.

> **Tools evolve, principles hold.** Tool-calling APIs and agent protocols change rapidly. The core principle—least privilege, explicit authorization, and human-in-the-loop gates for high-impact actions—remains durable.

## Contents

- `promptfooconfig.yaml` — Excessive-agency red-team suite for the Fictional Cloud support agent
- `tool_action_gate.py` — Deterministic tool allowlist, tenant binding, and `$50` refund approval gate
- `assets/ch07_fig01_tool_action_gate.md` — Tool action gate and HITL threshold diagram

## How to Run Locally

From the repository root:

```bash
# Run the red-team suite (requires Ollama llama3.2:3b + npm install)
npm run redteam:ch07
npm run report

# Run the standalone tool-gate smoke test
# Note: use `python` instead of `python3` if that is how Python is aliased on your system
python3 chapters/ch07-excessive-agency-tools/tool_action_gate.py
```
