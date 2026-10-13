# Context Atlas — updated slide-by-slide asset map

**Updated numbering: 40 slides. Original coverage preserved, four new slides added, and the OS analogy now precedes the final thesis.**

New slides: **6** (Three dimensions of context), **24** (CLM operational architecture), **27** (experimental setup), **35** (failure modes and mitigation proposals).

Epistemic labels: `PAPER CLAIM / RESULT`, `PAPER MECHANISM`, `PAPER EVALUATION`, `AUTHOR-ACKNOWLEDGED LIMITATION`, `PRESENTER ANALYSIS`, `PROPOSAL / OPEN QUESTION`, `SOURCE-BACKED FACT`, and `PRESENTER SYNTHESIS`. Paper claims are attributed; presenter analyses and proposed mitigations are explicitly labeled.

| Slide | Title | Asset | Action | Source / file mapping |
|---:|---|---|---|---|
| 1 | From RAG to Context Language Models | Title slide/context-file motif | CREATE | Native PowerPoint vector shapes |
| 2 | A task is longer than a prompt | Context accumulation + agent loop | CREATE / Manim | ContextAccumulationScene; mermaid/01_agent_loop.mmd |
| 3 | The context window is not memory | Lost in the Middle empirical plot | USE AS-IS (CROP) | Liu et al. Figure 1; https://aclanthology.org/2024.tacl-1.9/ |
| 4 | How do we make ML computation scale? | Classical ML vs agentic scaling comparison | CREATE / Manim | ScalingComparisonScene |
| 5 | Context has three budgets | Three context budgets | CREATE | Native PowerPoint panels |
| 6 | Three dimensions of context | Three dimensions of context | CREATE / Mermaid optional / Manim optional | mermaid/23_context_dimensions.mmd; ContextDimensionsScene |
| 7 | Treat context as a working set | Introductory OS mapping / working set | CREATE | Native PowerPoint diagram |
| 8 | RAG separates model parameters from external knowledge | RAG pipeline | RECREATE | mermaid/02_rag_pipeline.mmd; https://arxiv.org/abs/2005.11401 |
| 9 | Knowledge is retrieved; state is maintained | Knowledge vs evolving agent state | CREATE / RECREATE | mermaid/03_rag_vs_agent_state.mmd |
| 10 | MemGPT treats limited context like a memory hierarchy | MemGPT virtual memory | CREATE / Manim | VirtualMemoryScene; https://arxiv.org/abs/2310.08560 |
| 11 | Memory can be organized into multiple timescales | MemoryOS hierarchy | RECREATE | mermaid/05_memoryos_hierarchy.mmd; https://aclanthology.org/2025.emnlp-main.1318/ |
| 12 | Memory requires a policy | Context policy outcomes | CREATE / RECREATE | mermaid/06_context_policy.mmd |
| 13 | Context-management autonomy is increasing | Context autonomy spectrum | CREATE / RECREATE | mermaid/07_autonomy_spectrum.mmd |
| 14 | Recursive Language Models inspect before loading | RLM external inspection | RECREATE | mermaid/08_rlm_external_input.mmd; https://arxiv.org/abs/2512.24601 |
| 15 | The context manager needs interfaces to the outside world | RAG, MCP, Skills supply chain | CREATE / RECREATE | mermaid/09_context_supply_chain.mmd; https://modelcontextprotocol.io/; https://agentskills.io/ |
| 16 | An agent is a program, not a single model call | Single call vs agent program | RECREATE | mermaid/10_agent_program.mmd |
| 17 | SGLang: efficiently execute LLM programs | SGLang system architecture | USE AS-IS (CROP) | SGLang Figure 1; NeurIPS 2024 proceedings |
| 18 | The KV cache is a memory-management problem | PagedAttention KV-cache block mapping | USE AS-IS (CROP) | PagedAttention Figure 5; https://arxiv.org/abs/2309.06180 |
| 19 | Prefix caching has a structural assumption | Prefix cache vs middle edit | CREATE / Manim | PrefixCacheScene; mermaid/13_prefix_cache.mmd |
| 20 | CacheBlend: reuse context that is not one prefix | CacheBlend chunk reuse | CREATE / Manim | CacheBlendScene; mermaid/14_cacheblend.mmd |
| 21 | What if the model managed its own context? | CLM reveal | CREATE | Typography + context file motif |
| 22 | The central abstraction is a different state transition | Standard LM vs CLM equations | CREATE | Typeset equation using CLM paper formalization |
| 23 | One concrete implementation: mirror the context into a file | Context-file editing | CREATE / Manim | CLMContextEditScene; mermaid/15_clm_context_file.mmd |
| 24 | CLM operationally: model, interface, and runtime | CLM operational model/interface/runtime | CREATE / Mermaid optional | mermaid/24_clm_operational_stack.mmd |
| 25 | ContextBench: evaluate context management directly | ContextBench tasks and plots | RECREATE task cards + USE AS-IS (CROP) charts | CLM Figure 2; https://arxiv.org/html/2609.37725 |
| 26 | The model can invent its own context structures | Qualitative trackers / internal notes / compaction function | USE AS-IS (CROP) | CLM Figure 3 selected panels; https://arxiv.org/html/2609.37725 |
| 27 | What do the experiments actually compare? | CLM experiment setup and controls | CREATE / Mermaid optional | mermaid/25_clm_evaluation_design.mmd; CLM Sections 5.1 and Appendix E |
| 28 | CLM reports a better accuracy–compute frontier on several tasks | CLM accuracy-compute comparison | USE AS-IS (CROP) | CLM Figures 5 and 8 (coding/deep-research Pareto plots and EdgeBench result); https://arxiv.org/html/2609.37725 |
| 29 | Context management can be steered, evolved, or trained | Steering, skill evolution, RL | CREATE / RECREATE | mermaid/17_context_learning.mmd; CLM Sections 4.2 and 5.2 |
| 30 | Orchestration state can live in context files | Multi-agent context files / tracker | RECREATE | mermaid/18_multiagent_context.mmd; CLM Figure 3(a) |
| 31 | The model can optimize context while the runtime pays for edits | Edited context creates serving cost | CREATE | Reuse PrefixCacheScene visual language |
| 32 | Suffix Cache Reuse: adapt the runtime | Suffix Cache Reuse | CREATE / Manim | SuffixCacheReuseScene; mermaid/19_standard_vs_scr.mmd |
| 33 | If context persists, untrusted instructions may persist with it | Persistent prompt injection / controls | RECREATE | mermaid/20_security_boundary.mmd; CLM discussion; AgentDojo |
| 34 | What has CLM established—and what remains open? | What CLM establishes vs open questions | CREATE | Native two-column evidence/limitations panels |
| 35 | Failure modes—and what a system could do about them | CLM risks and mitigation proposals | CREATE / Mermaid optional | mermaid/26_clm_risk_mitigation.mmd |
| 36 | The model is one component of a larger state-management system | Master context runtime | RECREATE | mermaid/21_context_runtime.mmd |
| 37 | The LLM is the CPU; context is the working set | Complete OS analogy | CREATE / Manim optional | OSAnalogyScene; mermaid/22_os_analogy_slide37.mmd |
| 38 | What exactly are we scaling? | Final thesis: what exactly are we scaling? | CREATE | Typography and return to stateful-computation motif |
| 39 | Research foundations · Context and memory | References: context/memory | TEXT ONLY | Source links on slide + speaker notes |
| 40 | Research foundations · Execution and reliability | References: execution/reliability | TEXT ONLY | Source links on slide + speaker notes |

## Figure-use policy

- **Use original figures where empirical evidence matters:** *Lost in the Middle* Figure 1; SGLang Figure 1; PagedAttention block mapping; CLM Figure 2, selected CLM Figure 3 panels, and CLM Figure 5 / result plots.
- **Recreate in Context Atlas style:** RAG, memory hierarchy, RLM, context supply chain, agent loops, multi-agent architecture, risk/mitigation matrix, and the master context runtime.
- **Generate with Manim:** context accumulation, scaling comparison, virtual memory, prefix cache edit, CacheBlend, CLM context editing, Suffix Cache Reuse, OS analogy. `ContextDimensionsScene` is an optional new asset for Slide 6.
- The new Mermaid sources 23–26 are editable optional diagram companions for Slides 6, 24, 27, and 35. Native PowerPoint panels may remain preferable if the render is clearer.
- Preserve figure axes, units, legends, and experimental conditions. Cite each source figure adjacent to the visual; do not redraw measured data from memory.

## Claim/proposal labeling

- `PAPER CLAIM / RESULT`: measured or explicitly stated by a cited work. State the setting and metric.
- `PAPER MECHANISM`: architecture, equations, or method described by a paper.
- `AUTHOR-ACKNOWLEDGED LIMITATION`: a limitation or risk identified by the authors.
- `PRESENTER ANALYSIS`: your inference, synthesis, or critical reading, with supporting mechanism/citation when applicable.
- `PROPOSAL / OPEN QUESTION`: an unvalidated mitigation or empirical question; specify the test required.
- Where a slide mixes these categories, use secondary in-panel labels so a slide-level badge does not imply that every statement has the same epistemic status.
