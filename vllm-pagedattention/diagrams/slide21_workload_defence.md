```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "background": "#0B1020",
    "primaryColor": "#121A2B",
    "primaryTextColor": "#F8FAFC",
    "primaryBorderColor": "#1F2937",
    "lineColor": "#22D3EE",
    "fontFamily": "Aptos"
  }
}}%%

flowchart TB

    R["Current workload"]:::input --> D{"Primary bottleneck?"}:::decision

    D -->|Memory| M1["Better KV-cache utilization"]:::memory
    M1 --> M2["More requests fit"]:::memory
    M2 --> M3["More batching"]:::memory
    M3 --> M4["Potential throughput benefit"]:::memory

    D -->|Compute| C1["Paging overhead remains"]:::compute
    C1 --> C2["Memory savings may not increase throughput"]:::compute
    C2 --> C3["Prefer lower-indirection execution"]:::compute

    H["THEORETICAL HYPOTHESIS"]:::hypothesis

    H -.-> M4
    H -.-> C3

    classDef input fill:#121A2B,stroke:#F59E0B,color:#F8FAFC,stroke-width:2px;
    classDef decision fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
    classDef memory fill:#121A2B,stroke:#22D3EE,color:#F8FAFC,stroke-width:1.5px;
    classDef compute fill:#121A2B,stroke:#FB7185,color:#F8FAFC,stroke-width:1.5px;
    classDef hypothesis fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
```