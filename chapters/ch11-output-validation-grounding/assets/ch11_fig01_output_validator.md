```mermaid
flowchart TD
    A["1. Primary LLM Completion"]:::dark --> B["2. Canary & Secret Scan<br/>Tripwire String Match"]:::blue
    B -->|2.1 Secret Detected| F["Safe Fallback Response<br/>Log SecOps Breach Alert"]:::red
    B -->|2.2 Token Clean| C["3. Policy & Tone Inspection<br/>Dollar Caps & Hostile Tone"]:::blue
    C -->|3.1 Policy Violation| F
    C -->|3.2 Tone Approved| D["4. Grounding & Schema Check<br/>Source ID & JSON Validation"]:::blue
    D -->|4.1 Hallucinated Source| F
    D -->|4.2 Fully Grounded| E["5. Verified Customer Delivery<br/>Render Clean Completion"]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
