```mermaid
flowchart LR
    S0["<b>Days 1 to 14</b><br/>Baseline<br/> 54 Local Probes"]:::dark
    P1["<b>Days 15 to 30</b><br/>Foundation<br/> ai-risk-manifest.yaml"]:::blue
    P2["<b>Days 31 to 60</b><br/>Guardrails<br/> RAG Isolation &amp; $50 Cap"]:::neutral
    P3["<b>Days 61 to 90</b><br/>Automation<br/> Kill-Switch Drill"]:::blue
    FW(["<b>Eval-Security<br/>Flywheel</b><br/>Ship Boldly &amp; Hold the Line"]):::green

    S0 --> P1 --> P2 --> P3 --> FW -.-> S0

    classDef dark fill:#0f172a,stroke:#0f172a,color:#ffffff,stroke-width:2px
    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:1.5px
    classDef neutral fill:#f8fafc,stroke:#64748b,color:#0f172a,stroke-width:1.5px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:1.5px
```