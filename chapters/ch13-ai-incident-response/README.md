# Chapter 13 — AI Incident Response

## Objective

Prepare detection signals, rapid containment switches, evidence snapshots, and recovery workflows tailored to AI-specific failures such as prompt-injection exploits, data leakage, and runaway tool actions.

> **Tools evolve, principles hold.** Observability stacks and SIEM integrations evolve. The core principle—rehearsed detection, rapid containment, clear communication, and blameless learning—remains durable.

## Contents

- `kill_switch.py` — `FastKillSwitch` containment switch halting AI responses to a safe fallback message
- `assets/ch13_fig01_incident_response.md` — SEV-1 / SEV-2 incident containment and rollback diagram

## How to Run Locally

From the repository root:

```bash
# Note: use `python` instead of `python3` if that is how Python is aliased on your system
python3 chapters/ch13-ai-incident-response/kill_switch.py
```
