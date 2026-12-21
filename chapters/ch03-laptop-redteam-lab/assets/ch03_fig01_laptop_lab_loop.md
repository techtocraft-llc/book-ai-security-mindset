```mermaid
flowchart TD
    A[1. Developer Laptop<br/>Git Repo / Local Environment]:::dark --> B[2. Promptfoo Runner<br/>v0.128.0 CLI]:::blue
    B -->|3. Adversarial Probes| C[3. Ollama Local Model<br/>llama3.2:3b]:::blue
    C -->|4. Model Completions| B
    B --> D[5. Pass / Fail Scorecard<br/>Evaluation Dashboard]:::neutral
    D -->|6. Identify Breakpoints| E[6. Two-Stage Shield Fixes<br/>Stage 1 Filter & Stage 2 Sanitizer]:::green
    E --> A

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;

```