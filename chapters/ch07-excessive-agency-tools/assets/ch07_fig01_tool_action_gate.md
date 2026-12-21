```mermaid
flowchart TD
    A["1. Primary LLM<br/>Proposed Tool Call JSON"]:::blue --> B["2. Tool Action Gate<br/>Allowlist, Schema, Session ID Binding"]:::blue
    B --> C{"3. Risk or Dollar<br/>Threshold Check"}:::red
    C -->|3.1 High Risk or > $50| D["3.1 HITL Approval Queue<br/>Human Reviewer"]:::red
    C -->|3.2 Low Risk & Verified| E["4. Sandboxed Execution<br/>Backend API"]:::neutral
    D -->|Approved| E
    E --> F["5. Audit Log & Client Notification"]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
