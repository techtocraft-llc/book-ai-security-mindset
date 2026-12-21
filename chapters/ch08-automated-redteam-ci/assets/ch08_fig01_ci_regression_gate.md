```mermaid
flowchart TD
    subgraph PRGate["Pull Request Trigger (Prompt / Tool Change)"]
        A["1. Developer Pull Request"]:::dark --> B["2. Tier A: Fast Regression Gate<br/>(< 2 min, 15-30 Probes)"]:::blue
        B --> C{"3. Deterministic &<br/>Rubric Checks"}:::neutral
        C -->|3.1 0 Critical Failures| D["4.1 Pass: Merge Allowed"]:::green
        C -->|3.2 Failures > 0| E["4.2 Fail: Block Merge & Upload Report"]:::red
    end
    subgraph NightlyScan["Scheduled Staging Audit"]
        F["1. Nightly Timer / Cron"]:::dark --> G["2. Tier B: Nightly Deep Scan<br/>(Full Plugin & Strategy Suite)"]:::blue
        G --> H["3. Evaluation Scorecard & SecOps Alerting"]:::neutral
    end

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
