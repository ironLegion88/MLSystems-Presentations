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

    subgraph REQUESTS["ACTIVE REQUESTS"]
        direction TB

        A["Request A<br/>KV · KV · KV · KV"]:::request
        B["Request B<br/>KV · KV · KV"]:::request
        C["Request C<br/>KV · KV · KV · KV · KV"]:::request
        D["Request D<br/>KV · KV"]:::request
        E["Request E<br/>KV · KV · KV · KV"]:::request
    end

    subgraph GPU["GPU MEMORY"]
        direction TB
        W["Model weights<br/>persistent"]:::weights
        K["Growing KV caches<br/>for all active requests"]:::cache
        O["Other memory"]:::other
        L["Limited capacity"]:::limit
    end

    A --> K
    B --> K
    C --> K
    D --> K
    E --> K

    W --> L
    K --> L
    O --> L

    classDef request fill:#121A2B,stroke:#22D3EE,color:#F8FAFC,stroke-width:1.5px;
    classDef weights fill:#121A2B,stroke:#94A3B8,color:#F8FAFC,stroke-width:1.5px;
    classDef cache fill:#121A2B,stroke:#22D3EE,color:#F8FAFC,stroke-width:2px;
    classDef other fill:#121A2B,stroke:#1F2937,color:#94A3B8,stroke-width:1px;
    classDef limit fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
```