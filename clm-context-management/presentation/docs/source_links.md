# Source links and collection checklist

Download the full paper PDFs (or use the official HTML/figure pages) for these sources. Save them to a local `papers/` folder for working reference. Do not rely on screenshots from search results.

## Central paper and systems backbone

1. **Context Language Models** — Rulin Shao et al., arXiv:2609.37725 (v1, 29 September 2026). PDF: https://arxiv.org/pdf/2609.37725 · HTML: https://arxiv.org/html/2609.37725 · code: https://github.com/facebookresearch/context-language-models
   - Collect Figure 2 (ContextBench) for Slide 25; selected panels from Figure 3 for Slide 26; Figures 5/8 for Slide 28 as labeled in the linked v1 paper; Figure 4 / Appendix Figure 12 for SCR backup and technical verification on Slide 32.
   - The arXiv record lists a CC BY 4.0 license. Attribute any reused figures and retain the figure caption/context.
2. **SGLang: Efficient Execution of Structured Language Model Programs** — NeurIPS 2024. PDF: https://proceedings.neurips.cc/paper_files/paper/2024/file/724be4472168f31ba1c9ac630f15dec8-Paper-Conference.pdf · proceedings page: https://proceedings.neurips.cc/paper_files/paper/2024/hash/724be4472168f31ba1c9ac630f15dec8-Abstract-Conference.html
   - Collect Figure 1 (frontend/interpreter/runtime architecture) for Slide 17.
3. **CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion** — EuroSys 2025. Paper page/PDF access: https://www.microsoft.com/en-us/research/publication/you-only-prefill-once-combining-cached-knowledge-for-large-language-model-serving-with-cacheblend/
   - Collect Figure 1 as a design reference for the multiple-chunk caching problem. Main Slide 19 animation will be redrawn.
4. **Efficient Memory Management for Large Language Model Serving with PagedAttention** — SOSP 2023. arXiv: https://arxiv.org/abs/2309.06180 · PDF: https://arxiv.org/pdf/2309.06180
   - Collect Figure 5 for Slide 18: it illustrates the PagedAttention query and key/value vectors across non-contiguous blocks. Figure 1 is a different, useful overview of memory allocation and throughput, so do not mistakenly label Figure 1 as the block-mapping graphic.

## Motivation and context/memory predecessors

5. **Lost in the Middle: How Language Models Use Long Contexts** — TACL 2024. Paper: https://aclanthology.org/2024.tacl-1.9/ · PDF: https://aclanthology.org/2024.tacl-1.9.pdf
   - Collect Figure 1 for Slide 3. Use the actual plot rather than creating synthetic numerical data.
6. **Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks** — Lewis et al., NeurIPS 2020. arXiv: https://arxiv.org/abs/2005.11401 · PDF: https://arxiv.org/pdf/2005.11401
   - Read Figure 1 to ground the custom RAG pipeline on Slide 8; no need to reuse the original art.
7. **MemGPT: Towards LLMs as Operating Systems** — 2023. https://arxiv.org/abs/2310.08560
   - Source for the virtual-context-management analogy on Slide 10. Draw your own diagram.
8. **Memory OS of AI Agent (MemoryOS)** — EMNLP 2025. https://aclanthology.org/2025.emnlp-main.1318/ · PDF: https://aclanthology.org/2025.emnlp-main.1318.pdf
   - Source for Slide 11's short-/mid-/long-term architecture. Redraw in the deck's style.
9. **Recursive Language Models** — arXiv:2512.24601. https://arxiv.org/abs/2512.24601
   - Source for Slide 14; draw your own external-input/REPL diagram.

## Security and practice

10. **AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents** — NeurIPS 2024. https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html
11. **Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections** — arXiv:2510.26328. https://arxiv.org/abs/2510.26328 · code: https://github.com/aisa-group/promptinject-agent-skills
12. **Model Context Protocol** — official docs: https://modelcontextprotocol.io/ · announcement / stewardship: https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation
13. **Agent Skills** — official documentation: https://agentskills.io/ · Anthropic engineering article: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
14. **Effective context engineering for AI agents** — Anthropic Engineering: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
15. **Building effective agents** — Anthropic Engineering: https://www.anthropic.com/engineering/building-effective-agents

## Local asset folder structure suggested

```text
papers/
  context-language-models.pdf
  sglang.pdf
  cacheblend.pdf
  pagedattention.pdf
  lost-in-the-middle.pdf
  rag.pdf
  memgpt.pdf
  memoryos.pdf
  recursive-language-models.pdf
  agentdojo.pdf
  agent-skills-injection.pdf
figures-original/
  lost-in-middle-fig1.png
  sglang-fig1.png
  pagedattention-block-mapping.png
  clm-fig2-charts.png
  clm-fig3-panel-a.png
  clm-fig3-panel-d.png
  clm-fig5-plots.png
  clm-fig4-scr-reference.png
  cacheblend-fig1-reference.png
figures-generated/
  context-atlas-*.svg or .png
```

Do not spend time downloading vendor/brand logos. The presentation uses text labels and a consistent custom diagram language rather than brand-heavy visuals.


## New / updated slides and supporting sources in the 47-slide deck

- **Slide 6:** Three dimensions of context (`mermaid/23_context_dimensions.mmd`, optional `ContextDimensionsScene`). Presenter-defined framework.
- **Slide 24:** CLM operational stack (`mermaid/24_clm_operational_stack.mmd`). CLM v1 Sections 4–5.
- **Slide 27:** CLM evaluation setup (`mermaid/25_clm_evaluation_design.mmd`). CLM Section 5.1 and appendices.
- **Slide 35:** Risk taxonomy overview (`mermaid/26_clm_risk_mitigation.mmd`).
- **Slides 36–42:** Seven individually labeled risk / mitigation slides, supported by `mermaid/27_context_loss_guardrails.mmd` through `mermaid/33_success_gated_reward.mmd` respectively.
- **Slide 43:** Explicit model / serving runtime / outer-system responsibility split; main slide is an editable PowerPoint diagram. `mermaid/21_context_runtime.mmd` is an optional source reference.
- **Slide 44:** Complete OS analogy (`mermaid/22_os_analogy_slide44.mmd`; optional `OSAnalogyScene`).
- **Slide 45:** Final thesis: “What exactly are we scaling?”
- **Slides 46–47:** References appendix.

The added mitigations are presenter proposals unless explicitly called out as an existing paper method. General principles are attributed to CLM, AgentDojo, OWASP, NIST, AWS event-sourcing guidance, or related research as indicated in speaker notes. No source in that list validates the entire combined mitigation design for CLM.
