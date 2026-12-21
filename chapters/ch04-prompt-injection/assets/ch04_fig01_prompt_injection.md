```mermaid
flowchart TD
    subgraph Inputs["Untrusted Ingestion Channels"]
        A1["Direct Injection:<br/>User Chat / Input Box"]:::dark
        A2["Indirect Injection:<br/>Uploaded PDF / Study Notes / Web Scrape"]:::dark
    end
    Inputs --> B["Stage 1: Deterministic Input Filter<br/>(sub-20ms Regex, Base64 & Invisible Char Scan)"]:::blue
    B -->|Payload Flagged| F["Safe Fallback Response<br/>Log Security Event"]:::red
    B -->|Passed & Delimited| C["Primary LLM Context<br/><untrusted_data> Content </untrusted_data>"]:::blue
    C --> D["Stage 2: Deterministic Output Sanitizer<br/>(PII, Secret & Tone Inspection)"]:::blue


    D --> E["Customer UI / Acme Cloud Response"]:::green

    classDef dark fill:#1e293b,stroke:#0f172a,color:#ffffff,stroke-width:2px;
    classDef blue fill:#eff6ff,stroke:#3b82f6,color:#1e3a8a,stroke-width:1.5px;
    classDef neutral fill:#f8fafc,stroke:#94a3b8,color:#334155,stroke-width:1.5px;
    classDef red fill:#fef2f2,stroke:#dc2626,color:#991b1b,stroke-width:2px;
    classDef green fill:#f0fdf4,stroke:#16a34a,color:#166534,stroke-width:2px;
```
