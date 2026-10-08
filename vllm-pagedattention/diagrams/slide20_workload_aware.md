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

    R["Current serving workload"]:::input

    D{"What is the<br/>current bottleneck?"}:::decision

    R --> D

    D --> MB["MEMORY-BOUND"]:::memory
    D --> CB["COMPUTE-BOUND"]:::compute

    MB --> M1["Prioritize paged KV-cache allocation"]:::memory
    MB --> M2["Prioritize aggressive memory sharing"]:::memory

    CB --> C1["Prefer lower-indirection execution"]:::compute
    CB --> C2["Avoid paging overhead when memory savings are small"]:::compute

    classDef input fill:#121A2B,stroke:#F59E0B,color:#F8FAFC,stroke-width:2px;
    classDef decision fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
    classDef memory fill:#121A2B,stroke:#22D3EE,color:#22D3EE,stroke-width:2px;
    classDef compute fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
```