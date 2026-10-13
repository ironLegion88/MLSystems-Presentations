# Context Atlas — updated 47-slide presentation package

This bundle contains the editable source assets and documentation for the Context Atlas ML Systems presentation.

## Locked slide sequence

- Slides 1–35: problem framing, prior context/memory systems, SGLang/cache serving, CLM proposal and results, and risk overview.
- Slides 36–42: seven detailed CLM risk analyses, each with explicit epistemic label, mitigation proposal, and speaker-note support.
- Slide 43: context runtime with explicit division of responsibility between the model, serving runtime, and outer system.
- Slide 44: full OS analogy.
- Slide 45: final thesis, “What exactly are we scaling?”
- Slides 46–47: references appendix.

The PowerPoint contains speaker scripts in notes. See `context_atlas_updated_presentation_script.md` in the complete package for the full scripts in standalone Markdown.

## Visual language

- Canvas `#FAF7F2`; surface `#FFFFFF`; ochre `#C49A6C`; sand `#E8DCCB`; ink `#332F2B`.
- Model/inference `#426A8C`; context/data flow `#397F78`; memory/persistence `#8973A8`; efficiency/cache reuse `#64865B`; risk/invalidation `#C15D4B`.
- Inter for prose, IBM Plex Mono for context files and code snippets.

## Epistemic label rules

See `epistemic_labels_guide.md`. The key labels are `PAPER CLAIM / RESULT`, `PAPER MECHANISM`, `PAPER EVALUATION`, `AUTHOR-ACKNOWLEDGED LIMITATION / RISK`, `PRESENTER ANALYSIS`, `PROPOSAL / OPEN QUESTION`, `SOURCE-BACKED FACT`, and `PRESENTER SYNTHESIS`. Use explicit text labels and border style, not color alone. A source-backed risk does not make an untested mitigation source-backed.

## Contents

```text
context_atlas_bundle/
├── README.md
├── slide_asset_map.md
├── assets_manifest.csv
├── epistemic_labels_guide.md
├── assets_notes/source_links.md
├── manim/context_atlas_scenes.py
└── mermaid/*.mmd
```

## Manim scene → slide mapping

| Slide | Scene | Purpose |
|---:|---|---|
| 2 | `ContextAccumulationScene` | Agent steps accumulate observations; compact working context |
| 4 | `ScalingComparisonScene` | Classical ML vs stateful agentic computation |
| 6 | `ContextDimensionsScene` | WHAT / HOW / WHERE presenter framework (optional; native slide is included) |
| 10 | `VirtualMemoryScene` | Move information to/from external memory |
| 19 | `PrefixCacheScene` | Prefix reuse versus a middle edit |
| 20 | `CacheBlendScene` | Cached retrieved chunks and selective recomputation |
| 23 | `CLMContextEditScene` | CLM edits a context file and syncs it to live context |
| 32 | `SuffixCacheReuseScene` | Standard prefix reuse versus SCR |
| 44 | `OSAnalogyScene` | Complete 10-row OS → agent-system analogy |

### Render examples

Install Manim Community Edition and its normal system dependencies first. The code was syntax-checked but not rendered in this environment because Manim CE was not installed; first renders must be inspected for fit and legibility.

```bash
manim -pql manim/context_atlas_scenes.py ScalingComparisonScene
manim -qh -r 1920,1080 manim/context_atlas_scenes.py ContextDimensionsScene
manim -qh -r 1920,1080 manim/context_atlas_scenes.py OSAnalogyScene
```

## Mermaid source map

All diagrams are editable `.mmd` source. Render with Mermaid CLI:

```bash
mmdc -i mermaid/29_adaptive_scr.mmd -o adaptive_scr.svg -b '#FAF7F2'
```

Or open `https://mermaid.live/`. The sources were not rendered by Mermaid CLI in the creation environment, so inspect their output before insertion. Most diagrams use a left-to-right layout to fit widescreen slides; for the 10-row OS analogy table, the native PowerPoint layout or Manim is preferable if a Mermaid rendering becomes too dense.

## Reused vs recreated source figures

Use original paper figures for evidence where the source plot or architecture itself matters: *Lost in the Middle* Figure 1, SGLang Figure 1, PagedAttention Figure 5, CLM Figure 2, selected CLM Figure 3 panels, and CLM Figures 5/8 as mapped in `slide_asset_map.md`. Preserve figure data, axes, legends, benchmark names, model settings, and captions. Recreate conceptual diagrams such as RAG, memory hierarchy, RLM, security controls, adaptive SCR, auditability, and the context runtime in the Context Atlas style.

## Test status

- 47-slide PowerPoint rendered successfully and passed the slide overflow check.
- Speaker notes were verified to exist across the deck.
- Manim source syntax was checked; animations were not rendered here.
- Mermaid diagrams are editable sources and should be visually checked after rendering.
