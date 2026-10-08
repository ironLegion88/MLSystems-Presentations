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

    R["Request / workload characteristics"]:::input

    R --> C{"What kind of<br/>workload?"}:::decision

    C --> S["Short or irregular sequence<br/>→ smaller blocks"]:::small
    C --> L["Long sequence<br/>→ larger blocks"]:::large
    C --> H["High sharing opportunity<br/>→ smaller blocks"]:::small

    S --> O["Selected block size"]:::output
    L --> O
    H --> O

    classDef input fill:#121A2B,stroke:#F59E0B,color:#F8FAFC,stroke-width:2px;
    classDef decision fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
    classDef small fill:#121A2B,stroke:#22D3EE,color:#22D3EE,stroke-width:2px;
    classDef large fill:#121A2B,stroke:#2DD4BF,color:#2DD4BF,stroke-width:2px;
    classDef output fill:#121A2B,stroke:#2DD4BF,color:#F8FAFC,stroke-width:2px;
```