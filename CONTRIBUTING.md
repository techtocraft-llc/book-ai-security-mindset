# Contributing

Thank you for helping keep *The AI Security Mindset* companion repository accurate and useful for readers.

## What We Welcome

Pull Requests and Issues are welcome for:

- **Typo and clarity fixes** in READMEs, comments, or lab instructions.
- **Updated tool flags or YAML schemas** when dependencies such as Promptfoo or Ollama evolve.
- **New defensive test cases** or guardrail examples that stay runnable locally with minimal setup.

## Before You Submit a Pull Request

1. **Test locally** against the pinned tooling (`npm install` and the relevant chapter script, e.g. `npm run redteam:ch01`).
2. **Keep changes focused** — one fix or enhancement per PR makes review faster.
3. **Follow the repository layout** — place chapter-specific configs under `chapters/chXX-*/` and visuals under that chapter's `assets/` folder.
4. **Never commit secrets or real data:**
   - Do **not** commit API keys, tokens, credentials, or `.env` files.
   - Do **not** commit real customer data, proprietary prompts, or PII. Use synthetic placeholder values only.
5. **Respect community norms** — please follow our [Code of Conduct](CODE_OF_CONDUCT.md) in all issues, PRs, and discussions.
