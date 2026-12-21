```mermaid
flowchart TD
    A["1. Untrusted User Input"]:::dark --> B["2. Structural Bounds Check<br/>Length Ceiling & Unicode Strip"]:::blue
    B -->|2.1 Over Limit or Malformed| F["Safe Fallback Response<br/>Log Ingestion Violation"]:::red
    B -->|2.2 Normalized String| C["3. Base64 & Override Scanner<br/>Regex & Decode Inspection"]:::blue
    C -->|3.1 Override Signature Found| F
    C -->|3.2 Clean Text| D["4. Secret & PII Scrubber<br/>Mask API Keys & Emails"]:::blue
    D --> E["5. Delimited Prompt Assembly<br/>&lt;untrusted_input&gt; Context"]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
