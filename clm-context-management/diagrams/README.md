# Mermaid source index — Context Atlas (47 slides)

These files are editable Mermaid source diagrams, using a compact left-to-right structure where appropriate and the Context Atlas semantic palette. Render or inspect in https://mermaid.live/ before inserting into the final presentation. Mermaid CLI was not available in the generation environment, so validate the final layout and line wrapping at slide size.

| File | Slide | Purpose |
|---|---:|---|
| `01_agent_loop.mmd` | 2 | Agent loop and evolving state |
| `02_rag_pipeline.mmd` | 8 | RAG acquisition pipeline |
| `03_rag_vs_agent_state.mmd` | 9 | Retrieved knowledge vs evolving task state |
| `04_virtual_memory.mmd` | 10 | Virtual context management |
| `05_memoryos_hierarchy.mmd` | 11 | Short/mid/long-term memory |
| `06_context_policy.mmd` | 12 | Retain, summarize, offload, evict |
| `07_autonomy_spectrum.mmd` | 13 | Fixed policy → model-selected actions → editable context |
| `08_rlm_external_input.mmd` | 14 | Recursive inspection of external input |
| `09_context_supply_chain.mmd` | 15 | RAG, MCP, Skills |
| `10_agent_program.mmd` | 16 | Agent control flow |
| `11_sglang_runtime.mmd` | 17 | Simplified SGLang runtime |
| `12_kv_cache.mmd` | 18 | KV-cache reuse |
| `13_prefix_cache.mmd` | 19 | Prefix cache vs middle edit |
| `14_cacheblend.mmd` | 20 | Multi-chunk cache reuse |
| `15_clm_context_file.mmd` | 23 | Editable context file and sync |
| `16_contextbench.mmd` | 25 | ContextBench diagnostic task taxonomy |
| `17_context_learning.mmd` | 29 | Instruction, skill evolution, RL |
| `18_multiagent_context.mmd` | 30 | Multi-agent contexts and tracker |
| `19_standard_vs_scr.mmd` | 32 | Standard prefix reuse vs SCR |
| `20_security_boundary.mmd` | 33 | Untrusted content, context, action gate |
| `21_context_runtime.mmd` | 43 | Master context runtime; responsibility boundaries should be explicit in native slide |
| `22_os_analogy_slide44.mmd` | 44 | Complete OS analogy; use native table/Manim if Mermaid is crowded |
| `23_context_dimensions.mmd` | 6 | WHAT / HOW / WHERE framework |
| `24_clm_operational_stack.mmd` | 24 | CLM model/interface/runtime layers |
| `25_clm_evaluation_design.mmd` | 27 | Experimental controls and benchmark matrix |
| `26_clm_risk_mitigation.mmd` | 35 | Risk overview |
| `27_context_loss_guardrails.mmd` | 36 | Immutable evidence and compact working context |
| `28_context_security_controls.mmd` | 37 | Provenance, write policies, action checks |
| `29_adaptive_scr.mmd` | 38 | Adaptive SCR with exact-prefill fallback (proposal) |
| `30_end_to_end_cost.mmd` | 39 | Model and deployment cost metrics |
| `31_generalization_evaluation.mmd` | 40 | Held-out generalization evaluation |
| `32_audit_log_event_sourcing.mmd` | 41 | Append-only event log, snapshots, replay |
| `33_success_gated_reward.mmd` | 42 | Success-gated efficiency reward with guardrails |
