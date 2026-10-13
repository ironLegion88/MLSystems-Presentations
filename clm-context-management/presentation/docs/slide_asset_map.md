# Context Atlas — slide-wise asset map

**Locked numbering:** Slides 1–33 remain as in the storyboard. Slide 34 is the new complete OS analogy immediately after “What exactly are we scaling?”. Bibliography slides move to 35–36.

Legend:
- **CREATE** = original diagram, chart, animation or layout made for this deck.
- **RECREATE** = redraw the concept in the Context Atlas visual system; cite the source.
- **USE AS-IS (CROP)** = place a figure/panel from the source paper with attribution; do not recolor the data or change its meaning.
- **OPTIONAL / BACKUP** = collect for source verification or Q&A, not required in the main slide.
- **TEXT ONLY** = no external asset required.

| Slide | Asset(s) | Action | Source / file mapping |
|---:|---|---|---|
| 1 | Warm title slide; context-file motif | CREATE | Native slide shapes; palette in `README.md` |
| 2 | Agent loop + accumulating context document | CREATE as Manim | `manim/context_atlas_scenes.py` → `ContextAccumulationScene`; optional `mermaid/01_agent_loop.mmd` |
| 3 | “Lost in the Middle” U-shaped performance plot | USE AS-IS (CROP) | Liu et al., Figure 1 or a clear relevant plot crop; official open paper: https://aclanthology.org/2024.tacl-1.9/ |
| 4 | “How do we make ML computation scale?” vs “What exactly are we scaling?” | CREATE as Manim | `ScalingComparisonScene`; optional static backup via Slide 15/21 diagrams |
| 5 | Information / inference / control budgets | CREATE | Native three-column layout; no external image |
| 6 | Introductory OS mapping (CPU, working set, storage, scheduler) | CREATE | Native PowerPoint table or shapes; keep shorter than Slide 34 |
| 7 | RAG pipeline | RECREATE | `mermaid/02_rag_pipeline.mmd`; cite Lewis et al. (2020), https://arxiv.org/abs/2005.11401. Do not copy the original figure layout. |
| 8 | RAG knowledge vs evolving agent state | CREATE / RECREATE | `mermaid/03_rag_vs_agent_state.mmd` |
| 9 | Virtual-memory analogy; move detail out of and back into context | CREATE as Manim | `VirtualMemoryScene`; optional `mermaid/04_virtual_memory.mmd`; source concept: MemGPT, https://arxiv.org/abs/2310.08560 |
| 10 | MemoryOS hierarchy | RECREATE | `mermaid/05_memoryos_hierarchy.mmd`; source paper https://aclanthology.org/2025.emnlp-main.1318/ |
| 11 | Context policy outcomes: retain / summarize / offload / evict | CREATE / RECREATE | `mermaid/06_context_policy.mmd` |
| 12 | Fixed harness → constrained actions → model-managed context | CREATE / RECREATE | `mermaid/07_autonomy_spectrum.mmd`; cite CLM related-work section: https://arxiv.org/abs/2609.37725 |
| 13 | Recursive Language Models: inspect large external input through an environment | RECREATE | `mermaid/08_rlm_external_input.mmd`; source https://arxiv.org/abs/2512.24601 |
| 14 | RAG, MCP, Skills as distinct context/capability sources | CREATE / RECREATE | `mermaid/09_context_supply_chain.mmd`; official MCP docs https://modelcontextprotocol.io/ ; Agent Skills https://agentskills.io/ |
| 15 | Single model call vs stateful agent program | RECREATE | `mermaid/10_agent_program.mmd`; optionally borrow workflow vocabulary from https://www.anthropic.com/engineering/building-effective-agents |
| 16 | SGLang frontend/interpreter/runtime system architecture | USE AS-IS (CROP) for Figure 1; add custom callouts | Official NeurIPS paper PDF: https://proceedings.neurips.cc/paper_files/paper/2024/file/724be4472168f31ba1c9ac630f15dec8-Paper-Conference.pdf ; optional simplified companion `mermaid/11_sglang_runtime.mmd` |
| 17 | PagedAttention KV-cache blocks / logical-to-physical mapping | USE AS-IS (CROP) from Figure 5 (non-contiguous KV blocks); Figure 1 is an optional overview of KV-cache allocation/throughput, not the block-mapping figure | vLLM paper https://arxiv.org/abs/2309.06180 ; supporting explainer https://vllm-project.github.io/2023/06/20/vllm.html |
| 18 | Prefix-cache hit vs middle edit; mismatch marks recompute boundary | CREATE as Manim | `PrefixCacheScene`; optional static `mermaid/13_prefix_cache.mmd` |
| 19 | CacheBlend: reuse cached states from multiple chunks + selective recomputation | CREATE as Manim; collect original figure as optional reference | `CacheBlendScene`; `mermaid/14_cacheblend.mmd`; paper page https://www.microsoft.com/en-us/research/publication/you-only-prefill-once-combining-cached-knowledge-for-large-language-model-serving-with-cacheblend/ |
| 20 | Dark CLM reveal | CREATE | Typography only; no external image |
| 21 | Standard append-only context equation vs CLM context transformation | CREATE | Typeset equations in slide software; notation from CLM paper, https://arxiv.org/abs/2609.37725 |
| 22 | Context-file editing and synchronization | CREATE as Manim | `CLMContextEditScene`; static alternative `mermaid/15_clm_context_file.mmd` |
| 23 | ContextBench task taxonomy + empirical results | RECREATE task cards; USE AS-IS (CROP) for the bottom accuracy-vs-context-pressure charts in CLM Figure 2 if readable | CLM Figure 2, https://arxiv.org/pdf/2609.37725 (PDF printed page 4); static taxonomy in `mermaid/16_contextbench.mmd` |
| 24 | Qualitative examples: tracker and reusable compaction function | USE AS-IS (CROP) selected panels from CLM Figure 3, preferably panels (a) and (d); add deck-style labels without altering content | CLM Figure 3, https://arxiv.org/pdf/2609.37725 (PDF printed page 5) |
| 25 | Accuracy versus prefix-reuse FLOPs on coding/deep research benchmarks | USE AS-IS (CROP) CLM Figure 5's three scatter plots; add the metric interpretation in custom text | CLM Figure 5, https://arxiv.org/pdf/2609.37725 (PDF printed page 7) |
| 26 | Instruction → evolved skill → learned policy | CREATE / RECREATE | `mermaid/17_context_learning.mmd`; use numbers from CLM paper Table 2 / Section 5.2 with context labels |
| 27 | Multiple context files and shared orchestration tracker | RECREATE | `mermaid/18_multiagent_context.mmd`; optional CLM Figure 3(a) as an example already used on Slide 24 |
| 28 | The same edit causing standard prefix re-prefill | CREATE | Reuse visual language from `PrefixCacheScene`; do not introduce a new diagram style |
| 29 | Standard prefix reuse vs Suffix Cache Reuse | CREATE as Manim; original source figure for backup | `SuffixCacheReuseScene`; optional source: CLM Figure 4 / Appendix Figure 12, https://arxiv.org/pdf/2609.37725 |
| 30 | Untrusted tool/document content → context → action / validation boundary | RECREATE | `mermaid/20_security_boundary.mmd`; AgentDojo https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html ; Skills injection study https://arxiv.org/abs/2510.26328 |
| 31 | “Established by paper” vs “still open” evidence/limitations panel | CREATE | Native two-column slide; no external image |
| 32 | Master context-runtime architecture | RECREATE | `mermaid/21_context_runtime.mmd`; make final production version native vectors if Mermaid is too dense |
| 33 | Dark final thesis: model computation → stateful computation | CREATE | Typography and one loop motif; no external image |
| 34 | Complete OS analogy table, immediately after Slide 33 | CREATE as Manim or native table | `OSAnalogyScene`; optional `mermaid/22_os_analogy_slide34.mmd` if the renderer stays legible |
| 35 | Research references: RAG / long context / memory / RLM / CLM | TEXT ONLY | Full citations + clickable URLs |
| 36 | Research references: SGLang / PagedAttention / CacheBlend / AgentDojo / MCP / Skills | TEXT ONLY | Full citations + clickable URLs |

## Figure-use policy

- The **main deck** will reuse only the figures where original experimental evidence is valuable and hard to redraw faithfully: *Lost in the Middle* Figure 1, SGLang Figure 1, PagedAttention's block-mapping figure, CLM Figure 2's charts, CLM Figure 3 selected qualitative panels, and CLM Figure 5's comparison plots.
- Concepts such as RAG, MemGPT, MemoryOS, RLM, context policy, agent loops, multi-agent file architecture, and the context runtime will be **redrawn** in the Context Atlas visual language.
- CLM Figure 4 / Appendix Figure 12 and CacheBlend Figure 1 should be collected for technical cross-checking. Since Slides 18, 19, and 29 have dedicated Manim animations, those originals are backup/reference assets unless the final slides need a small source inset.
- For source figure reuse, preserve its scientific data, axes, legend, and conclusion. Cropping whitespace is fine; changing colors or removing qualifiers from a plotted result is not. Place a visible citation directly beside each cropped figure. Check each paper's reuse terms before distributing the final deck beyond the classroom.
