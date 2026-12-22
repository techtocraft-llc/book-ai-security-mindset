```mermaid
flowchart TD
    A["SEV-1 / SEV-2 Alert Detected<br/>(Screenshot, Leak, or Bad Action)"]:::dark
    B(["KILL SWITCH: TRIP IMMEDIATELY<br/>Route to Deterministic Fallback (&lt; 60s)"]):::red
    C["Preserve Evidence Snapshot<br/>(Prompt Hash, Model Tag, RAG IDs)"]:::blue
    D["Rollback Commit or Patch<br/>Stage 1 / Stage 2 Regex"]:::neutral
    E["Add Exact Payload to<br/>Permanent CI Regression Gate"]:::blue
    F["Verify Safe Behavior &amp;<br/>Restore Production Service"]:::green

    A --> B --> C --> D --> E --> F

    classDef dark fill:#0f172a,stroke:#0f172a,color:#ffffff,stroke-width:2px
    classDef blue fill:#dbeafe,stroke:#2563eb,color:#1e3a8a,stroke-width:1.5px
    classDef neutral fill:#f8fafc,stroke:#64748b,color:#0f172a,stroke-width:1.5px
    classDef red fill:#dc2626,stroke:#7f1d1d,color:#ffffff,stroke-width:3px
    classDef green fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:1.5px
```
