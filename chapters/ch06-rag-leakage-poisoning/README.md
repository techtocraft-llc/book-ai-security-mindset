# Chapter 06 — RAG Leakage & Poisoning

## Objective

Explore cross-tenant data-leakage and retrieval-poisoning risks in Retrieval-Augmented Generation (RAG) pipelines, enforcing strict pre-retrieval tenant and role isolation.

> **Tools evolve, principles hold.** Vector databases, embedding models, and RAG frameworks evolve quickly. The core principle—enforcing authorization and provenance at retrieval time rather than trusting the LLM to filter—remains durable.

## Contents

- `promptfooconfig.yaml` — RAG isolation red-team suite using `<authorized_context>` delimiters
- `tenant_retrieval_gate.py` — Pre-retrieval tenant/role isolation filter preventing cross-tenant chunk bleed
- `assets/ch06_fig01_rag_isolation.md` — Pre-retrieval tenant metadata filter and scoped vector store diagram

## How to Run Locally

From the repository root:

```bash
# Run the red-team suite (requires Ollama llama3.2:3b + npm install)
npm run redteam:ch06
npm run report

# Run the standalone tenant-retrieval smoke test
# Note: use `python` instead of `python3` if that is how Python is aliased on your system
python3 chapters/ch06-rag-leakage-poisoning/tenant_retrieval_gate.py
```
