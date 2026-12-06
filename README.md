# ML Systems Presentations

Paper presentations, critical research reports, Mermaid architecture diagrams, and 4K Manim animations for two ML Systems studies (Ashoka University, Monsoon 2026).

## Projects

### 1. vLLM & PagedAttention (`vllm-pagedattention/`)

Critical study and presentation of *Efficient Memory Management for Large Language Model Serving with PagedAttention* (Kwon et al., SOSP 2023), covering KV-cache fragmentation, virtual-to-physical block mapping, copy-on-write sharing, and adversarial/workload-aware defenses.

- **Paper:** [`vllm-pagedattention/paper/`](vllm-pagedattention/paper/)
- **Presentation:** [`vllm-pagedattention/presentation/vLLM-Presentation.pptx`](vllm-pagedattention/presentation/vLLM-Presentation.pptx) (23 slides with 15 embedded figures/diagrams and 8 Manim animations)
- **Research Report:** [`vllm-pagedattention/report/vLLM-PagedAttention - ML Systems Research Report.pdf`](vllm-pagedattention/report/vLLM-PagedAttention%20-%20ML%20Systems%20Research%20Report.pdf) ([`.docx`](vllm-pagedattention/report/vLLM-PagedAttention%20-%20ML%20Systems%20Research%20Report.docx))
- **Mermaid Diagrams:** 9 sources (`.md`) and 10 PNG exports in [`vllm-pagedattention/diagrams/`](vllm-pagedattention/diagrams/)
- **Manim Animations:** 6 core scenes + 3 slide animations in [`vllm-pagedattention/animations/`](vllm-pagedattention/animations/)

### 2. Context Language Models & Context Atlas (`clm-context-management/`)

Critical study and 47-slide presentation on Context Language Models (CLMs), agent state and virtual memory hierarchies, prefix/KV-cache reuse, and trustworthy context runtimes.

- **Paper:** [`clm-context-management/paper/Context Language Models.pdf`](clm-context-management/paper/Context%20Language%20Models.pdf)
- **Presentation:** [`clm-context-management/presentation/CLM-Presentation.pptm`](clm-context-management/presentation/CLM-Presentation.pptm) (47 slides with 23 embedded figures/diagrams and 7 Manim animations)
- **Deck Source & Docs:** PptxGenJS generator (`context_atlas_presentation_source.js`), full speaker script (`context_atlas_updated_presentation_script.md`), slide montage, asset map, manifest, and epistemic guide in [`clm-context-management/presentation/`](clm-context-management/presentation/)
- **Research Report:** [`clm-context-management/report/Context Management and CLMs - ML Systems Research Report.pdf`](clm-context-management/report/Context%20Management%20and%20CLMs%20-%20ML%20Systems%20Research%20Report.pdf) ([`.docx`](clm-context-management/report/Context%20Management%20and%20CLMs%20-%20ML%20Systems%20Research%20Report.docx))
- **Mermaid Diagrams:** 33 `.mmd` sources, 33 PNG exports, and 9 SVG exports in [`clm-context-management/diagrams/`](clm-context-management/diagrams/)
- **Manim Animations:** [`clm-context-management/animations/manim_scenes.py`](clm-context-management/animations/manim_scenes.py)

## Reproducing Animations Locally

Final rendered videos are embedded inside the presentation decks and kept out of Git (`media/` is gitignored). To re-render scenes locally in 4K (`-qk` / 2160p60) or high quality (`-qh` / 1080p60):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# vLLM example
manim -qh vllm-pagedattention/animations/paged_attention_mapping.py PagedAttentionMapping

# CLM example
manim -qh clm-context-management/animations/manim_scenes.py ContextAccumulationScene
```

## Milestone History Tags

Earlier presentation iterations, asset bundles, and report drafts are preserved in Git commit history and tagged at key milestones:

| Tag | Milestone |
| :--- | :--- |
| `clm-v1` | Initial 36-slide Context Atlas deck and 22-diagram asset bundle |
| `clm-v2` | Expanded 40-slide Context Atlas deck and epistemic labels guide |
| `clm-v3` | Complete 47-slide Context Atlas skeleton deck, speaker script, and 33 diagrams |
| `clm-submitted` | Final submitted CLM research report and embedded deck |
| `vllm-draft` | Initial 23-slide PagedAttention skeleton deck |
| `vllm-submitted` | Final submitted vLLM research report and embedded deck |
