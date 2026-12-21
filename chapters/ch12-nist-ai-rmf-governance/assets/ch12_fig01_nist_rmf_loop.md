```mermaid
flowchart TD
    G["⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀<b>GOVERN⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀</b><br/>Ownership - Risk Tiers - HITL Approval Caps"]:::green
  
    G --> M1["<b>⠀⠀⠀⠀MAP</b><br/>ai-risk-manifest.yaml<br/>Attack Surface & Blast Radius"]:::blue
    G --> M2["<b>⠀⠀⠀⠀MEASURE</b><br/>Promptfoo CI Gates<br/>Canary & Eval Receipts"]:::blue
    G --> M3["<b>⠀⠀⠀⠀MANAGE</b><br/>Two-Stage Shield<br/>Kill Switch & SEV Playbook"]:::blue

    M1 --> F["⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀<b>FOUNDATION⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀</b><br/>Visibility - Tenant - Isolation - I/O - Filters - Telemetry"]:::dark
    M2 --> F
    M3 --> F

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
