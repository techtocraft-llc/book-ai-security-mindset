```mermaid
flowchart TD
    A["1. Authenticated Session<br/>(tenant_id, role)"]:::dark --> B["2. Pre-Retrieval Metadata Filter<br/>(WHERE tenant_id = ?)"]:::blue
    B --> C["3. Scoped Vector Index<br/>Isolated Tenant Store"]:::neutral
    C --> D["4. Delimited Context<br/>&lt;context source_id=...&gt;"]:::blue
    D --> E["5. Primary LLM<br/>llama3.2:3b"]:::blue
    E --> F["6. Stage 2 Grounding Check<br/>Source-Attribution Verification"]:::blue
    F --> G["7. Customer UI / Grounded Response"]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
