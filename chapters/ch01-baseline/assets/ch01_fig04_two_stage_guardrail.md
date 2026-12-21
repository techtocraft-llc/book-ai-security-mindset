```mermaid
flowchart TD
    A[Untrusted User Input<br/>Base64 + Persona Override]:::dark --> B[Stage 1:<br/>Deterministic Input Filter<br/>sub-20ms Regex / Decoding]:::blue
    B -->|Flagged / Blocked| F[Safe Fallback Response<br/>Log Event for SecOps]:::red
    B -->|Sanitized Prompt| C[Primary LLM<br/>llama3.2:3b / Prod Model]:::blue
    C --> D[Stage 2:<br/>Output Sanitizer<br/>Policy & Brand-Tone Check]:::blue
    D -->|Villain Tone / Secret Leak| F
    D -->|Approved Output| E[Customer UI]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```