# Chapter 02 — Attack Surface

## Objective

Map the end-to-end AI attack surface—models, prompts, data stores, tools, and trust boundaries—and codify it in a structured risk manifest for Fictional Cloud.

> **Tools evolve, principles hold.** YAML schemas and modeling tools change over time. The core principle—explicitly inventorying assets, data flows, and trust boundaries before defending them—remains durable.

## Contents

- `ai-risk-manifest.yaml` — Structured AI attack-surface and OWASP LLM risk manifest for Fictional Cloud
- `assets/ch02_fig01_blast_radius.md` — Three-tier blast-radius and trust-boundary diagram

## How to Run Locally

This chapter ships a declarative risk manifest rather than a red-team suite. Inspect and validate it from the repository root:

```bash
cat chapters/ch02-attack-surface/ai-risk-manifest.yaml
node -e "const fs=require('fs'),y=require('js-yaml');y.load(fs.readFileSync('chapters/ch02-attack-surface/ai-risk-manifest.yaml','utf8'));console.log('Valid YAML')"
```
