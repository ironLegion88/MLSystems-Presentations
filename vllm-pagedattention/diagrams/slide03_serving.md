```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "background": "#0B1020",
    "primaryColor": "#121A2B",
    "primaryTextColor": "#F8FAFC",
    "primaryBorderColor": "#1F2937",
    "lineColor": "#22D3EE",
    "secondaryColor": "#121A2B",
    "tertiaryColor": "#0B1020",
    "fontFamily": "Aptos"
  }
}}%%

flowchart LR

    subgraph USERS["MANY USERS"]
        direction TB
        A["User A"]:::user
        B["User B"]:::user
        C["User C"]:::user
        D["User D"]:::user
        E["User E"]:::user
    end

    S["LLM SERVING<br/>SYSTEM"]:::system

    G["GPU<br/>LLM inference"]:::gpu

    A --> S
    B --> S
    C --> S
    D --> S
    E --> S

    S --> G

    classDef user fill:#121A2B,stroke:#22D3EE,color:#F8FAFC,stroke-width:1.5px;
    classDef system fill:#121A2B,stroke:#2DD4BF,color:#F8FAFC,stroke-width:2px;
    classDef gpu fill:#121A2B,stroke:#2DD4BF,color:#F8FAFC,stroke-width:2px;
```