```mermaid
flowchart TD
    A["1. Govern: Ownership & Policies<br/>Define Roles, Tiers & HITL Caps"]:::dark --> B["2. Map: Risk Context<br/>Codify ai-risk-manifest.yaml"]:::blue
    B --> C["3. Measure: Continuous Testing<br/>Promptfoo CI Regression Gates"]:::blue
    C --> D{"3.1 Regression Gate Check<br/>0 Failures Allowed"}:::neutral
    D -->|3.1a Regression Found| E["Block Merge & Alert SecOps"]:::red
    D -->|3.1b Tests Passed| F["4. Manage: Production Shield<br/>Stage 1, Stage 2 & Kill Switch"]:::green
    F -->|Telemetry Feedback| A

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
