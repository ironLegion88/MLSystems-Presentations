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

flowchart LR

    subgraph CURRENT["CURRENT DESIGN"]
        F["Fixed block size"]:::current
        F2["One compromise<br/>for all workloads"]:::current
        F --> F2
    end

    subgraph PROPOSED["OUR EXTENSION"]
        A["Adaptive block size"]:::proposed
        A2["Different operating point<br/>for different workloads"]:::proposed
        A --> A2
    end

    CURRENT --> PROPOSED

    subgraph DEFENCE["THEORETICAL DEFENCE"]
        D1["Smaller blocks<br/>→ less wasted space"]:::benefit
        D2["Larger blocks<br/>→ better GPU parallelism"]:::benefit
        D3["Adaptation may reduce fragmentation<br/>without always paying the cost of very small blocks"]:::hypothesis
        D1 --> D3
        D2 --> D3
    end

    PROPOSED --> DEFENCE

    classDef current fill:#121A2B,stroke:#FB7185,color:#F8FAFC,stroke-width:2px;
    classDef proposed fill:#121A2B,stroke:#22D3EE,color:#22D3EE,stroke-width:2px;
    classDef benefit fill:#121A2B,stroke:#2DD4BF,color:#F8FAFC,stroke-width:1.5px;
    classDef hypothesis fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
```