# Context Atlas — updated slide-by-slide asset map

**Locked numbering: 47 slides.** Slides 36–42 present the seven risks and proposed mitigations individually. The closing sequence is **43 Context Runtime → 44 Complete OS Analogy → 45 What Exactly Are We Scaling? → 46–47 References**.

## Epistemic labels

The deck uses `PAPER CLAIM / RESULT`, `PAPER MECHANISM`, `PAPER EVALUATION`, `AUTHOR-ACKNOWLEDGED LIMITATION`, `PRESENTER ANALYSIS`, `PROPOSAL / OPEN QUESTION`, `SOURCE-BACKED FACT`, `PRESENTER SYNTHESIS`, and `SOURCE-BACKED REFERENCES`. The label marks the dominant status of the slide; use local panel labels where a slide mixes source-backed facts and proposal.

| Slide | Title | Asset | Action | Source / file mapping |
|---:|---|---|---|---|
| 1 | From RAG to Context Language Models | Title slide / context-file motif | CREATE | Native PowerPoint vector shapes; warm Context Atlas title treatment. |
| 2 | A task is longer than a prompt | Agent loop + accumulating context file | CREATE / MANIM | manim/context_atlas_scenes.py → ContextAccumulationScene; mermaid/01_agent_loop.mmd as static backup. |
| 3 | The context window is not memory | Lost in the Middle empirical plot | USE AS-IS (CROP) | Liu et al., Figure 1; https://aclanthology.org/2024.tacl-1.9/; preserve axis labels and legend. |
| 4 | How do we make ML computation scale? | Classical ML vs agentic scaling comparison | CREATE / MANIM | ScalingComparisonScene; on-slide comparison remains an editable fallback. |
| 5 | Context has three budgets | Information, inference, control constraints | CREATE | Native three-panel layout; present these as constraints. |
| 6 | Three dimensions of context | WHAT / HOW / WHERE framework | CREATE / MERMAID OPTIONAL / MANIM OPTIONAL | mermaid/23_context_dimensions.mmd; ContextDimensionsScene. Presenter-defined framework, not a single paper’s taxonomy. |
| 7 | Treat context as a working set | Introductory OS mapping | CREATE | Native PowerPoint diagram; distinguish analogy from architectural equivalence. |
| 8 | RAG separates model parameters from external knowledge | RAG pipeline | RECREATE | mermaid/02_rag_pipeline.mmd; Lewis et al. https://arxiv.org/abs/2005.11401. |
| 9 | Knowledge is retrieved; state is maintained | External knowledge vs evolving agent state | CREATE / RECREATE | mermaid/03_rag_vs_agent_state.mmd. |
| 10 | MemGPT treats limited context like a memory hierarchy | Virtual context management | CREATE / MANIM | VirtualMemoryScene; mermaid/04_virtual_memory.mmd; https://arxiv.org/abs/2310.08560. |
| 11 | Memory can be organized into multiple timescales | MemoryOS hierarchy | RECREATE | mermaid/05_memoryos_hierarchy.mmd; https://aclanthology.org/2025.emnlp-main.1318/. |
| 12 | Memory requires a policy | Retain / summarize / offload / evict | CREATE / RECREATE | mermaid/06_context_policy.mmd. |
| 13 | Context-management autonomy is increasing | Fixed policy → model-triggered actions → model-controlled context | CREATE / RECREATE | mermaid/07_autonomy_spectrum.mmd; CLM related work https://arxiv.org/html/2609.37725. |
| 14 | Recursive Language Models inspect before loading | External-input / REPL / recursive inspection | RECREATE | mermaid/08_rlm_external_input.mmd; https://arxiv.org/abs/2512.24601. |
| 15 | The context manager needs interfaces to the outside world | RAG / MCP / Skills supply chain | CREATE / RECREATE | mermaid/09_context_supply_chain.mmd; https://modelcontextprotocol.io/ and https://agentskills.io/. |
| 16 | An agent is a program, not a single model call | Single inference vs stateful agent loop | RECREATE | mermaid/10_agent_program.mmd; practitioner background https://www.anthropic.com/engineering/building-effective-agents. |
| 17 | SGLang: efficiently execute LLM programs | SGLang system architecture | USE AS-IS (CROP) | SGLang Figure 1; NeurIPS 2024 PDF: https://proceedings.neurips.cc/paper_files/paper/2024/file/724be4472168f31ba1c9ac630f15dec8-Paper-Conference.pdf. |
| 18 | The KV cache is a memory-management problem | PagedAttention non-contiguous KV blocks | USE AS-IS (CROP) | PagedAttention Figure 5; https://arxiv.org/abs/2309.06180. |
| 19 | Prefix caching has a structural assumption | Prefix hit vs middle edit | CREATE / MANIM | PrefixCacheScene; mermaid/13_prefix_cache.mmd. |
| 20 | CacheBlend: reuse context that is not one prefix | Chunk-level cached state + selective recomputation | CREATE / MANIM | CacheBlendScene; mermaid/14_cacheblend.mmd; paper https://www.microsoft.com/en-us/research/publication/you-only-prefill-once-combining-cached-knowledge-for-large-language-model-serving-with-cacheblend/. |
| 21 | What if the model managed its own context? | CLM reveal / dark pivot | CREATE | Native typography + context-file motif; CLM preprint https://arxiv.org/html/2609.37725. |
| 22 | The central abstraction is a different state transition | Append-only update vs context transformation equations | CREATE | Typeset notation after checking CLM formalization, Section 4. |
| 23 | One concrete implementation: mirror the context into a file | Context-file editing and synchronization | CREATE / MANIM | CLMContextEditScene; mermaid/15_clm_context_file.mmd. |
| 24 | CLM operationally: model, interface, and runtime | Existing model + editable-file interface + context policy | CREATE / MERMAID OPTIONAL | mermaid/24_clm_operational_stack.mmd; CLM Sections 4–5. |
| 25 | ContextBench: evaluate context management directly | Task cards + diagnostic results | RECREATE TASK CARDS + USE AS-IS (CROP) | CLM Figure 2; https://arxiv.org/html/2609.37725. |
| 26 | The model can invent its own context structures | Qualitative trackers / notes / reusable procedure | USE AS-IS (CROP) | Selected CLM Figure 3 panels; preserve original text/code and credit source. |
| 27 | What do the experiments actually compare? | Models, backbone, context/turn budgets, tasks, metrics | CREATE / MERMAID OPTIONAL | mermaid/25_clm_evaluation_design.mmd; CLM Section 5.1 and appendices. |
| 28 | CLM reports a better accuracy–compute frontier on several tasks | Accuracy vs prefix-reuse FLOPs charts | USE AS-IS (CROP) | CLM Figures 5 and 8 (as labeled by paper version); preserve benchmark and axis labels. |
| 29 | Context management can be steered, evolved, or trained | Instruction → skill evolution → RL | CREATE / RECREATE | mermaid/17_context_learning.mmd; CLM Sections 4.2 and 5.2. |
| 30 | Orchestration state can live in context files | Multiple contexts + shared tracker | RECREATE | mermaid/18_multiagent_context.mmd; CLM Figure 3(a) for evidence. |
| 31 | The model can optimize context while the runtime pays for edits | Edit changes prefix cache boundary | CREATE | Use visual language from PrefixCacheScene; no new source figure required. |
| 32 | Suffix Cache Reuse: adapt the runtime | Standard prefix reuse vs SCR | CREATE / MANIM | SuffixCacheReuseScene; mermaid/19_standard_vs_scr.mmd; CLM SCR section. |
| 33 | If context persists, untrusted instructions may persist with it | Persistent prompt injection and controls | RECREATE | mermaid/20_security_boundary.mmd; CLM discussion, AgentDojo https://arxiv.org/abs/2406.13352. |
| 34 | What has CLM established—and what remains open? | Evidence versus open questions | CREATE | Native two-column panels; differentiate paper evidence from external-validity questions. |
| 35 | Seven failure modes to test before treating CLM as a general systems pattern | Risk taxonomy overview | CREATE | Native category-labeled index for Slides 36–42; risks 2, 3, 7 explicitly acknowledged by paper, others presenter analysis. |
| 36 | Risk 1 · Compaction can erase facts needed much later | Immutable evidence + compact working state | CREATE / MERMAID | mermaid/27_context_loss_guardrails.mmd; CLM ContextBench retention tasks; proposal not a paper result. |
| 37 | Risk 2 · Untrusted instructions can become persistent state | Trust boundary, editable region, action permission checks | CREATE / MERMAID | mermaid/28_context_security_controls.mmd; CLM security discussion, AgentDojo, OWASP LLM Top 10 https://genai.owasp.org/llmrisk2023-24/llm01-prompt-injection/. |
| 38 | Risk 3 · Suffix Cache Reuse is an approximation | Adaptive exact-prefill fallback / bounded reuse proposal | CREATE / MERMAID | mermaid/29_adaptive_scr.mmd; CLM SCR appendix. Optional parallel research: SMem https://arxiv.org/abs/2609.32395; very recent preprint, not established production solution. |
| 39 | Risk 4 · Lower FLOPs do not guarantee lower deployment cost | Multi-metric end-to-end cost evaluation | CREATE / MERMAID | mermaid/30_end_to_end_cost.mmd; CLM prefix-reuse FLOPs definition and limitations. |
| 40 | Risk 5 · Benchmark wins do not settle generalization | Evaluation matrix across models / tasks / budgets / seeds | CREATE / MERMAID | mermaid/31_generalization_evaluation.mmd; general experimental-design principles. |
| 41 | Risk 6 · Mutable context complicates auditability and reconstruction | Immutable event log + snapshots + replay / rollback | CREATE / MERMAID | mermaid/32_audit_log_event_sourcing.mmd; event-sourcing pattern https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/event-sourcing-pattern.html. |
| 42 | Risk 7 · Efficiency objectives can be gamed | Success-gated efficiency objective + guardrails | CREATE / MERMAID | mermaid/33_success_gated_reward.mmd; CLM RL section explicitly motivates success-gated efficiency advantage. |
| 43 | A context runtime needs explicit responsibility boundaries | Model / serving runtime / outer-system trust architecture | CREATE / NATIVE DIAGRAM | Editable PowerPoint architecture: model manages context strategy; runtime manages inference/cache; outer system enforces permissions/provenance. |
| 44 | The LLM is the CPU; context is the working set | Complete OS-to-agent analogy | CREATE / MANIM OPTIONAL | OSAnalogyScene; mermaid/22_os_analogy_slide44.mmd. Presenter synthesis; explicitly state analogy is not equivalence. |
| 45 | What exactly are we scaling? | Final thesis / dark closing slide | CREATE | Native typography; synthesis of the prior argument, no new evidence introduced. |
| 46 | Research foundations · Context and memory | References: RAG / long context / memory / RLM / CLM | TEXT ONLY | Full citations with live URLs; CLM marked arXiv preprint, version and date. |
| 47 | Research foundations · Execution, security, and evaluation | References: SGLang / PagedAttention / CacheBlend / AgentDojo / standards | TEXT ONLY | Full citations with live URLs, plus OWASP / NIST / event-sourcing guidance. |

## Figure-use policy

- **Use original figures when empirical evidence matters:** *Lost in the Middle* Figure 1; SGLang Figure 1; PagedAttention Figure 5; CLM Figure 2; selected CLM Figure 3 panels; CLM Figures 5/8 as cited in the paper version. Preserve axes, legends, baselines, benchmark labels, and conditions.
- **Recreate in Context Atlas style:** RAG, memory, RLM, MCP/Skills, agent control flow, context autonomy, security/mitigation flows, adaptive SCR proposal, evaluation matrix, event-sourcing proposal, reward-gating proposal, and the final context-runtime architecture.
- **Generate with Manim:** Slides 2, 4, 10, 19, 20, 23, 32, and optionally 6 and 44. The rendering environment may not have Manim installed; sources are supplied, but each final clip must be rendered and visually inspected.
- **New Mermaid files:** 27–33 correspond to the seven risk slides (36–42). Files 23–26 cover Three Dimensions, CLM operational stack, evaluation design, and risk overview.
- **Original figures are evidence; recreated diagrams are explanations.** Never redraw numeric result plots from memory. Put a source citation directly adjacent to each reused plot or source-code excerpt. Verify the paper version, licence, and panel number before final insertion.

## Risk slide category and mitigation mapping

| Slide | Dominant category | Main proposed mitigation | Evidence / theory to cite |
|---:|---|---|---|
| 36 | Presenter analysis | Immutable evidence store; provenance; references; retention tests | CLM ContextBench retention tasks and general state-management reasoning |
| 37 | Author-acknowledged limitation | Immutable policy, provenance, narrow write permissions, sandboxing, action gate | CLM security discussion; AgentDojo; OWASP prompt injection / excessive agency |
| 38 | Author-acknowledged limitation | Adaptive SCR with exact-prefill fallback and quality checks; consider block-local alternatives as parallel research | CLM SCR analysis; SMem arXiv:2609.32395 is a very recent preprint |
| 39 | Presenter analysis | Report success, FLOPs, accelerator time, latency, tool/API cost, energy, memory, throughput | CLM’s prefix-reuse FLOPs definition; performance-evaluation principles |
| 40 | Presenter analysis | Cross-model, cross-task, cross-budget evaluation with held-out tasks and repeated trials | Scope of CLM’s model/benchmark settings; experimental-design practice |
| 41 | Presenter analysis | Immutable event log, versioned snapshots, context diffs, replay and rollback | AWS event-sourcing pattern: auditability and point-in-time reconstruction |
| 42 | Author-acknowledged risk | Success-gated efficiency reward; retention and safety guardrails; held-out verification | CLM explicitly discusses naive efficiency reward hacking and its success-gated advantage |

## Production notes

- Slides 35–42 deliberately distinguish the **existence of a risk** from the **status of a mitigation**. A risk can be source-backed while a proposed control remains unvalidated.
- The “three dimensions” and “context runtime” frames are presenter synthesis, not taxonomies claimed by the papers.
- The OS analogy is a teaching abstraction, not a claim that model context and operating-system memory have equivalent semantics or guarantees.
- Slide 43 makes the control boundary explicit: model/context policy, serving runtime, and outer-system trust/permissions are separate responsibilities.
