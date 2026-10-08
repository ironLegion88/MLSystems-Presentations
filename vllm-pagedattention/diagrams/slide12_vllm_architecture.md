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

    R["Incoming requests"]:::input

    subgraph VLLM["vLLM"]
        direction TB

        S["Centralized scheduler"]:::scheduler

        K["KV cache manager"]:::manager

        B["Block tables<br/>logical → physical"]:::blocks

        subgraph WORKERS["GPU WORKERS"]
            direction TB
            G["LLM execution"]:::worker
            P["PagedAttention"]:::paged
            G --> P
        end
    end

    R --> S

    S --> K
    S --> WORKERS
    K --> B
    B --> WORKERS

    P --> O["Generated tokens"]:::output

    classDef input fill:#121A2B,stroke:#22D3EE,color:#F8FAFC,stroke-width:2px;
    classDef scheduler fill:#121A2B,stroke:#2DD4BF,color:#F8FAFC,stroke-width:2px;
    classDef manager fill:#121A2B,stroke:#22D3EE,color:#F8FAFC,stroke-width:2px;
    classDef blocks fill:#121A2B,stroke:#22D3EE,color:#22D3EE,stroke-width:1.5px;
    classDef worker fill:#121A2B,stroke:#2DD4BF,color:#F8FAFC,stroke-width:1.5px;
    classDef paged fill:#121A2B,stroke:#22D3EE,color:#22D3EE,stroke-width:2px;
    classDef output fill:#121A2B,stroke:#2DD4BF,color:#F8FAFC,stroke-width:2px;
