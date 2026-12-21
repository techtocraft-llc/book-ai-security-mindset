```mermaid
flowchart TD
    A["1. Days 1 to 30: Foundation<br/>Risk Manifest & Local Red-Team Lab"]:::dark --> B["2. Days 31 to 60: Hardened Guardrails<br/>Two-Stage Shield & RAG Isolation"]:::blue
    B --> C["3. Days 61 to 90: CI Automation<br/>PR Regression Gates & Kill Switch Drill"]:::blue
    C --> D["4. Production Launch with Confidence<br/>Continuous Assurance & Telemetry"]:::green
    D -->|Eval-Security Flywheel| A

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
