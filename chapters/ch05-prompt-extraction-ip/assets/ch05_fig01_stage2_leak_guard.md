```mermaid
flowchart TD
    A[System Prompt + Canary Token]:::neutral --> B[Primary LLM<br/>llama3.2:3b]:::blue
    U[User Reframing Query]:::dark --> B
    B --> C[Generated Completion]:::blue
    C --> D[Stage 2 Leak Guard<br/>Canary & N-Gram Scan]:::blue
    D -->|Leak Detected| F[Fallback Neutral Message<br/>Log SecOps Incident]:::red
    D -->|Passed Check| E[Customer UI / Clean Response]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
