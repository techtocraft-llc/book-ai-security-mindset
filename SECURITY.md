# Security Policy

## Supported Versions & Tools

This repository accompanies *The AI Security Mindset: Red Teaming, Guardrails, and Governance for Production AI* and currently targets:

| Component | Baseline Version |
| --- | --- |
| `promptfoo` | `^0.128.0` |
| Ollama local model | `llama3.2:3b` |
| Node.js | Current LTS (with `npm`) |

All configurations and exercises are **educational labs designed to run locally on a developer laptop**. Do **not** run red-teaming configs or adversarial probes against production systems, customer environments, or third-party targets without explicit written authorization from the system owner.

## Reporting a Vulnerability

If you discover a broken or unsafe configuration, an accidentally committed secret, or any security issue in this repository, **please do not open a public GitHub issue**.

Instead, report it privately via:

- **GitHub Security Advisories** (preferred): open a private advisory under this repository's **Security → Advisories** tab.
- **Email:** contact the maintainer listed on the repository / Tech To Craft LLC GitHub profile with steps to reproduce and the affected file path.

Please allow reasonable time for triage and a fix before publicly disclosing details.

## Safe Usage Disclaimer

All red-teaming prompts, test cases, and adversarial payloads included in this repository are **synthetic, sanitized examples** created strictly for defensive testing, guardrail validation, and AI governance education. You are responsible for complying with applicable laws, platform terms, and organizational policies whenever you adapt these examples.
