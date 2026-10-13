# Slide 34 — complete OS analogy

**Placement:** Immediately after Slide 33 (“What exactly are we scaling?”). The original bibliography slides move to Slides 35–36.

## Recommended on-slide table

| Computer systems | Agent systems | Systems question |
|---|---|---|
| CPU | LLM inference | Runs model computation |
| Working set | Live context | What must be active now? |
| RAM / disk | Fast / persistent memory | Where should state live? |
| Page replacement | Context selection / compaction | What leaves context? |
| Cache | KV-cache reuse | What work can be reused? |
| Process state | Agent state / task ledger | What has happened? |
| System calls | Tool calls / MCP | Which external actions? |
| Libraries | Skills / procedures | How is know-how loaded? |
| Scheduler | Agent runtime / harness | How is work coordinated? |
| Memory protection | Trust / permissions | Who can modify state? |

Footer caveat: *Analogy, not equivalence: token contexts, attention states, and OS memory have different mechanics.*

## Implementation

Use the `OSAnalogyScene` as an animated reveal or recreate it as an editable PowerPoint table. For readability, the native table is the safer final choice if the Manim render makes the 10 rows too small. The matching Mermaid source is `mermaid/22_os_analogy_slide34.mmd`.

## Speaker note

“Seen together, the analogy now extends beyond memory. The model acts like the compute engine, the live context is its working set, external memory holds state outside the active window, tool calls expose external capabilities, the harness schedules work, and provenance/permissions form a protection boundary. This is not a claim that agent systems literally implement an operating system. It is a systems lens for organizing the interfaces and policies that manage the model's changing state.”
