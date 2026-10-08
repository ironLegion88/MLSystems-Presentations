```mermaid
%%{init: {
  "theme": "null",
  "themeVariables": {
    "background": "none",
    "primaryColor": "#121A2B",
    "primaryTextColor": "#F8FAFC",
    "primaryBorderColor": "#1F2937",
    "lineColor": "#22D3EE",
    "fontFamily": "Aptos"
  }
}}%%

flowchart LR

    subgraph OS["OPERATING SYSTEM"]
        LP["Logical pages"]:::cyan
        PP["Physical pages"]:::teal
        LP --> PP
    end

    subgraph V["vLLM"]
        LK["Logical KV blocks"]:::cyan2
        PK["Physical KV blocks"]:::teal2
        LK --> PK
    end

    OS ---|"same abstraction"| V

    T["Logical continuity<br/>does not require<br/>physical contiguity"]:::statement

    V --> T

    classDef cyan fill:#121A2B,stroke:#22D3EE,color:#22D3EE,stroke-width:2px;
    classDef teal fill:#121A2B,stroke:#2DD4BF,color:#2DD4BF,stroke-width:2px;
    classDef cyan2 fill:#121A2B,stroke:#22D3EE,color:#22D3EE,stroke-width:2px;
    classDef teal2 fill:#121A2B,stroke:#2DD4BF,color:#2DD4BF,stroke-width:2px;
    classDef statement fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
```