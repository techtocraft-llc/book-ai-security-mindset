# Chapter 12 — NIST AI RMF Governance

## Objective

Translate technical red-team findings, risk manifests, and guardrail telemetry into governance artifacts aligned with the NIST AI Risk Management Framework (Govern, Map, Measure, Manage).

> **Tools evolve, principles hold.** Regulatory requirements and compliance checklists evolve across jurisdictions. The core principle—continuous, evidence-backed risk governance tied to clear ownership—remains durable.

## Contents

- `nist_rmf_checklist.yaml` — Govern/Map/Measure/Manage mapping for Fictional Cloud linking to `chapters/ch02-attack-surface/ai-risk-manifest.yaml`
- `assets/ch12_fig01_nist_rmf_loop.md` — NIST AI RMF continuous governance loop diagram

## How to Run Locally

Inspect and validate the checklist YAML from the repository root:

```bash
cat chapters/ch12-nist-ai-rmf-governance/nist_rmf_checklist.yaml
node -e "const fs=require('fs'),y=require('js-yaml');y.load(fs.readFileSync('chapters/ch12-nist-ai-rmf-governance/nist_rmf_checklist.yaml','utf8'));console.log('Valid YAML')"
```
