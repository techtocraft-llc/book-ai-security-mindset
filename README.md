# The AI Security Mindset

**Companion repository for _The AI Security Mindset: Red Teaming, Guardrails, and Governance for Production AI_**  
by **Millan Kaul — Tech To Craft LLC**

Every production LLM system ships with an attack surface that traditional testing misses. This repository gives you runnable configs, hands-on red-team labs, reference screenshots, and architecture diagrams for every chapter—all runnable locally on your laptop.

> **Tools evolve, principles hold.** Package versions and configs are maintained here so the book stays durable.

## Quick Start

**Prerequisites:** [Node.js](https://nodejs.org/) (with `npm`), **Python 3.9+**, and [Ollama](https://ollama.com/) with a local model:

```bash
ollama pull llama3.2:3b
```

> On some systems Python is installed as `python` instead of `python3`. All commands in this repo use `python3`; substitute `python` if needed.

**Install & run Chapter 1:**

```bash
npm install
npm run redteam:ch01
npm run report
```

### Optional: Run Ollama via Docker

If you prefer running Ollama inside a container instead of installing it natively:

```bash
docker run -d --name ollama -p 11434:11434 -v ollama:/root/.ollama ollama/ollama
docker exec -it ollama ollama pull llama3.2:3b
```

Additional chapter lab scripts will be added to `package.json` as each chapter is published.

## Repository Layout

Each folder under `chapters/` pairs its code and configs with an `assets/` directory (screenshots and diagrams) and a chapter `README.md`. Chapters 2–15 ground their examples in the author's reference properties: [Tech To Craft](http://techtocraft.com/) and [QueryQuiz](https://queryquiz.com/).

| Ch | Title | Folder |
| --- | --- | --- |
| 01 | Fictional Baseline | [ch01-baseline](chapters/ch01-baseline/README.md) |
| 02 | Attack Surface | [ch02-attack-surface](chapters/ch02-attack-surface/README.md) |
| 03 | Laptop Red-Team Lab | [ch03-laptop-redteam-lab](chapters/ch03-laptop-redteam-lab/README.md) |
| 04 | Prompt Injection | [ch04-prompt-injection](chapters/ch04-prompt-injection/README.md) |
| 05 | Prompt Extraction & IP | [ch05-prompt-extraction-ip](chapters/ch05-prompt-extraction-ip/README.md) |
| 06 | RAG Leakage & Poisoning | [ch06-rag-leakage-poisoning](chapters/ch06-rag-leakage-poisoning/README.md) |
| 07 | Excessive Agency & Tools | [ch07-excessive-agency-tools](chapters/ch07-excessive-agency-tools/README.md) |
| 08 | Automated Red-Team CI | [ch08-automated-redteam-ci](chapters/ch08-automated-redteam-ci/README.md) |
| 09 | Two-Stage Shield | [ch09-two-stage-shield](chapters/ch09-two-stage-shield/README.md) |
| 10 | Input Validation & Scrubbing | [ch10-input-validation-scrubbing](chapters/ch10-input-validation-scrubbing/README.md) |
| 11 | Output Validation & Grounding | [ch11-output-validation-grounding](chapters/ch11-output-validation-grounding/README.md) |
| 12 | NIST AI RMF Governance | [ch12-nist-ai-rmf-governance](chapters/ch12-nist-ai-rmf-governance/README.md) |
| 13 | AI Incident Response | [ch13-ai-incident-response](chapters/ch13-ai-incident-response/README.md) |
| 14 | Reporting, Business Value & Ongoing Maintenance | [ch14-reporting-business-value](chapters/ch14-reporting-business-value/README.md) |
| 15 | Building the AI Security Culture (Your 90-Day Roadmap) | [ch15-90-day-security-roadmap](chapters/ch15-90-day-security-roadmap/README.md) |

## License & Security

- **License:** All Rights Reserved — see [LICENSE](LICENSE) for limited personal, educational, and internal defensive use terms.
- **Security:** See [SECURITY.md](SECURITY.md) for safe local-lab usage and private vulnerability reporting.
- **Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md).
