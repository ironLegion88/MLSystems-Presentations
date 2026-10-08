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

    A["Many requests"]:::problem
    B["Need batching"]:::problem
    C["Growing KV caches"]:::problem
    D["GPU memory becomes<br/>the bottleneck"]:::bottleneck

    E["Contiguous allocation<br/>wastes memory"]:::problem

    F["PagedAttention<br/>fixed-size KV blocks"]:::solution
    G["vLLM<br/>dynamic block management"]:::solution
    H["More requests fit"]:::result
    I["Higher serving throughput"]:::result

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I

    classDef problem fill:#121A2B,stroke:#FB7185,color:#F8FAFC,stroke-width:2px;
    classDef bottleneck fill:#121A2B,stroke:#F59E0B,color:#F59E0B,stroke-width:2px;
    classDef solution fill:#121A2B,stroke:#22D3EE,color:#22D3EE,stroke-width:2px;
    classDef result fill:#121A2B,stroke:#2DD4BF,color:#F8FAFC,stroke-width:2px;
```