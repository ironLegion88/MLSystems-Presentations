# Context Atlas — presentation asset bundle

This bundle contains **source assets and a slide-wise collection plan** for the Context Atlas ML Systems presentation. It is not a completed PowerPoint, and it does not contain downloaded/cropped paper figures.

## Locked slide numbering

- Slides 1–33 match the slide blueprint.
- **Slide 34 is the complete OS analogy**, inserted immediately after Slide 33 (“What exactly are we scaling?”).
- Slides 35–36 are the bibliography/reference slides.

## Visual language

- Canvas: `#FAF7F2`
- Surface: `#FFFFFF`
- Ochre: `#C49A6C`
- Sand: `#E8DCCB`
- Ink: `#332F2B`
- Model/inference: `#426A8C`
- Context/data flow: `#397F78`
- Memory/persistence: `#8973A8`
- Efficiency/cache reuse: `#64865B`
- Risk/invalidation: `#C15D4B`

Preferred typefaces: Inter for prose and IBM Plex Mono for context-file/code snippets. The Manim scenes can fall back to available system fonts; the preferred fonts should be installed locally to match the design best.

## Contents

```text
context_atlas_bundle/
├── README.md
├── slide_asset_map.md
├── assets_manifest.csv
├── assets_notes/
│   └── source_links.md
├── manim/
│   └── context_atlas_scenes.py
└── mermaid/
    ├── 01_agent_loop.mmd
    ├── ...
    └── 22_os_analogy_slide34.mmd
```

## Manim scenes

All animations are in `manim/context_atlas_scenes.py`. Scene → slide mapping:

| Slide | Scene | Purpose |
|---:|---|---|
| 2 | `ContextAccumulationScene` | Agent steps add observations; useful state is compacted |
| 4 | `ScalingComparisonScene` | Classical ML pipeline vs stateful agentic computation |
| 9 | `VirtualMemoryScene` | Move detail into persistent memory and retrieve useful state |
| 18 | `PrefixCacheScene` | Prefix reuse versus a middle-context edit |
| 19 | `CacheBlendScene` | Multiple cached chunks and selective recomputation |
| 22 | `CLMContextEditScene` | Model edits a context file and synchronizes live context |
| 29 | `SuffixCacheReuseScene` | Standard prefix reuse versus SCR |
| 34 | `OSAnalogyScene` | Complete 10-row OS → agent-system analogy |

### Rendering

Install Manim Community Edition and its system dependencies locally. The code avoids `MathTex`/LaTeX rendering, but Manim still requires its normal rendering dependencies and FFmpeg.

From the `manim/` folder, preview a scene:

```bash
manim -pql context_atlas_scenes.py ScalingComparisonScene
```

Render a slide-quality MP4:

```bash
manim -qh -r 1920,1080 context_atlas_scenes.py ScalingComparisonScene
```

Replace `ScalingComparisonScene` with the desired class. For final versions, check that all typography fits the slide's safe area and that Inter / IBM Plex Mono are available on the rendering machine.

**Validation note:** the source was Python-syntax checked, but it was not rendered in this environment because Manim Community Edition is not installed here. Treat first renders as previews and make the usual visual-fit adjustments before final export.

## Mermaid diagrams

Each `.mmd` file is a standalone diagram, named by its slide purpose. The diagrams prefer `flowchart LR` and compact `TB` subgraphs to avoid tall single-column flowcharts. They use the Context Atlas color palette.

Render with Mermaid CLI (if installed):

```bash
mmdc -i mermaid/02_rag_pipeline.mmd -o rag_pipeline.svg -b '#FAF7F2'
```

Or paste an individual `.mmd` file into the Mermaid Live Editor: https://mermaid.live/ . Use SVG for production slides when possible. If a diagram is still too dense at projection size, recreate it as editable PowerPoint vectors rather than shrinking the text.

**Validation note:** the Mermaid sources are supplied as editable text; they were not visually rendered in this environment because Mermaid CLI is not installed here. Check them in Mermaid Live Editor before production.

## Figure use: source vs recreation

The slide asset map distinguishes the plan:

- **Use/crop from original papers:** *Lost in the Middle* Figure 1; SGLang Figure 1; the PagedAttention block-mapping figure; CLM Figure 2's charts; selected CLM Figure 3 panels; CLM Figure 5's result plots.
- **Recreate in Context Atlas style:** RAG pipeline, MemGPT/MemoryOS conceptual diagrams, RLM, agent loop, MCP/Skills map, context-policy progression, cache edit examples, threat boundary, and master context-runtime architecture.
- **Collect for technical checking / backup:** CacheBlend Figure 1 and CLM Figure 4 / Appendix Figure 12. The main slides use custom Manim animations for those mechanisms.

For reused figures, cite immediately beside the figure and respect the paper's license/reuse terms. Never redraw data points from memory: use the original figure or the paper's reported underlying data, and keep its axes, conditions, and baseline definitions clear.
