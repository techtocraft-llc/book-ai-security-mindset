```mermaid
flowchart TD

    subgraph T1["Tier 1: Brand & Policy Bruises (Acme Cloud)"]
        A1[Untrusted Text / User Inputs]:::dark --> B1[Stage 1 Input Filter]:::blue
        B1 --> C1[LLM Context Window]:::blue
    end
    subgraph T2["Tier 2: Data & Confidentiality"]
        C1 --> D2[Tenant-Scoped RAG Index]:::neutral
        D2 --> E2[PII Redaction Gate]:::blue
    end
    subgraph T3["Tier 3: Financial & Operational Action"]
        C1 --> F3[Tool / API Router]:::blue
        F3 --> G3{High-Risk / Dollar Threshold?}:::red
        G3 -->|Yes| H3[Human-in-the-Loop Approval]:::red
        G3 -->|No| I3[Read-Only / Sandboxed Action]:::neutral
    end
    C1 --> J[Stage 2 Output Sanitizer]:::blue
    J --> K[Customer UI]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```