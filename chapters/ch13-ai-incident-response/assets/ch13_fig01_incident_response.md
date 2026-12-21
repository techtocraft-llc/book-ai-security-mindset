```mermaid
flowchart TD
    A["1. Incident Alert<br/>SEV-1 / SEV-2 Anomaly Detected"]:::dark --> B["2. Contain (First 5 Min)<br/>Trip Kill Switch to Fallback"]:::blue
    B --> C["3. Snapshot Evidence<br/>Freeze Prompt Hash & Telemetry"]:::blue
    C --> D["4. Rollback or Patch<br/>Revert Git Commit & Deploy Rule"]:::blue
    D --> E["5. Permanent Test Gate<br/>Add Payload to CI Suite"]:::green
    E --> F["6. Restore Service<br/>Reset Flag to Active"]:::neutral

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
