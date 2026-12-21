```mermaid
flowchart TD
    A[1. Untrusted User Input]:::dark --> B[2. Stage 1:<br/>Deterministic Input Filter]:::blue
    B -->|2.1 Payload Blocked| F1[Safe Fallback Response &<br/>Audit Telemetry Log]:::red
    B -->|2.2 Input Approved| C[3. Primary LLM<br/>Delimited Context]:::blue
    C --> D[4. Stage 2:<br/>Deterministic Output Sanitizer]:::blue
    D -->|4.1 Policy Violation| F2[Safe Fallback Response &<br/>Audit Telemetry Log]:::red
    D -->|4.2 Completion Approved| E[5. Customer UI]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
