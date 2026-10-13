# Context Atlas — updated presentation script

**Deck:** *From RAG to Context Language Models: Building the Context Runtime for Long-Horizon Agents*  
**Slides:** 47 (including two reference slides)  
**Final sequence:** Slide 43, context-runtime responsibility boundaries → Slide 44, full OS analogy → Slide 45, final thesis → Slides 46–47, references appendix.

This document contains the full slide-wise speaker notes exported from the PowerPoint. They are intended as a spoken argument, not a literal readout of every bullet. Use the epistemic label on each slide to distinguish paper-reported evidence from presenter analysis. The source notes and asset map remain the authority for figure placement and asset filenames.

## Epistemic legend

- **PAPER CLAIM / RESULT** — an author-reported finding in a stated setting.
- **PAPER MECHANISM** — a described interface, method, equation, or implementation.
- **PAPER EVALUATION** — a benchmark, setup, comparison, or metric.
- **AUTHOR-ACKNOWLEDGED LIMITATION / RISK** — a limitation explicitly recognized by the paper.
- **PRESENTER ANALYSIS** — a deduction or critique based on a described mechanism or source.
- **PROPOSAL / OPEN QUESTION** — an unvalidated mitigation or an experiment required to test a hypothesis.
- **SOURCE-BACKED FACT** — a standard/ecosystem fact from official documentation.
- **PRESENTER SYNTHESIS** — original organizing framework or overall argument.

For mixed slides, panel labels have priority over the slide-wide label. In particular, the proposed mitigation on a risk slide is not itself established merely because the risk is source-backed.

---

## Slide 01 — From RAG to Context Language Models

**Epistemic status:** PRESENTER SYNTHESIS

**Visual / asset:** Title slide / context-file motif. **Action:** CREATE.

### Speaker script

This presentation examines context management as an ML systems problem. I will start with retrieval and memory systems, then look at how agents execute more complex stateful programs. The central paper, Context Language Models, proposes a different allocation of responsibility: instead of relying entirely on an external harness to manage context, the model itself can directly modify its context. I want to examine both the proposal and the systems consequences.


**Preparation / source note:** Native PowerPoint vector shapes; warm Context Atlas title treatment.


## Slide 02 — A task is longer than a prompt

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** Long-horizon agents accumulate state with every tool call and inference step.

**Visual / asset:** Agent loop + accumulating context file. **Action:** CREATE / MANIM.

### Speaker script

Consider an agent performing a codebase migration. The task may require hundreds of model calls, tool invocations, test runs, and observations. Each step produces information that could influence a future decision, but much of it eventually becomes redundant. The system must decide what to retain, what to summarize, what to retrieve again, and what can be discarded. This is not the same as writing a good initial prompt. It is the problem of maintaining useful state throughout an evolving computation.


**Preparation / source note:** manim/context_atlas_scenes.py → ContextAccumulationScene; mermaid/01_agent_loop.mmd as static backup.


## Slide 03 — The context window is not memory

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** More available context does not guarantee that relevant information will be used effectively.

**Visual / asset:** Lost in the Middle empirical plot. **Action:** USE AS-IS (CROP).

### Speaker script

The first motivation is that context capacity and context utilization are different properties. In Lost in the Middle, Liu and colleagues evaluate long-context models on multi-document question answering and key-value retrieval. Performance can degrade when relevant evidence is moved into the middle of a long input, even when the information remains present. This is not evidence that every model always follows exactly the same curve, but it demonstrates that increasing the context limit alone does not solve the problem. We need to care about which information enters the context, where it appears, and how the model uses it.


**Preparation / source note:** Liu et al., Figure 1; https://aclanthology.org/2024.tacl-1.9/; preserve axis labels and legend.


## Slide 04 — How do we make ML computation scale?

**Epistemic status:** PRESENTER ANALYSIS

**Visual / asset:** Classical ML vs agentic scaling comparison. **Action:** CREATE / MANIM.

### Speaker script

Most ML systems discussions begin with computation: how to train or serve a larger model, increase throughput, or reduce memory consumption. Those problems remain important here. But an agent introduces a larger unit of computation. It may perform retrieval, call tools, execute code, inspect results, and repeat that process hundreds of times. The output of one inference changes the state available to the next. So the question becomes: what exactly are we scaling? We are scaling a stateful program that repeatedly invokes a model, not just a single model invocation. This is supported by the structured-program perspective in SGLang (Zheng et al., NeurIPS 2024, https://proceedings.neurips.cc/paper_files/paper/2024/hash/724be4472168f31ba1c9ac630f15dec8-Abstract-Conference.html) and by agent workflow patterns that combine model calls, tools, routing, orchestration, and evaluation (Anthropic, Building Effective Agents, https://www.anthropic.com/engineering/building-effective-agents). The scaling distinction is my synthesis of those mechanisms, not a claim that classical ML is always stateless.


**Preparation / source note:** ScalingComparisonScene; on-slide comparison remains an editable fallback.


## Slide 05 — Context has three budgets

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** The same design can improve one budget while making another worse.

**Visual / asset:** Information, inference, control constraints. **Action:** CREATE.

### Speaker script

These constraints are related, but they are not identical. The information budget concerns whether the model sees the right evidence. The inference budget concerns the computation and memory required to process that evidence. The control budget concerns who decides which information to include and when to update it. A summarizer may reduce tokens but accidentally discard a critical fact; long-context utilization issues motivate this concern (Liu et al., Lost in the Middle, 2024). Retrieval may improve grounding while adding input tokens and latency, as the RAG design makes explicit (Lewis et al., 2020). Prefix caching and PagedAttention show that compute reuse and cache memory form another distinct dimension. The next slide organizes the design decisions into what information is available, how it is transformed, and where the control boundary resides.


**Preparation / source note:** Native three-panel layout; present these as constraints.


## Slide 06 — Three dimensions of context

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** A presenter-defined framework for separating information, policy, and control.

**Visual / asset:** WHAT / HOW / WHERE framework. **Action:** CREATE / MERMAID OPTIONAL / MANIM OPTIONAL.

### Speaker script

I will use three dimensions to organize the papers, and I want to be explicit that this is my synthesis rather than a taxonomy claimed by one source. Information asks what facts, observations, and procedures should be available. Policy asks how to select, compress, edit, or retrieve them. Control asks which component owns those operations and where enforcement lives. RAG, memory, and skills primarily supply information. RLM, compaction, and CLM concern different ways of deciding what to inspect or how to transform context. Harnesses, CLMs, and serving runtimes determine where control resides. The distinction will be useful later when we separate a context policy from its execution cost.


**Preparation / source note:** mermaid/23_context_dimensions.mmd; ContextDimensionsScene. Presenter-defined framework, not a single paper’s taxonomy.


## Slide 07 — Treat context as a working set

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** Operating systems offer a useful abstraction for reasoning about limited active state.

**Visual / asset:** Introductory OS mapping. **Action:** CREATE.

### Speaker script

The useful analogy is operating-system memory management. A process cannot keep every item on fast memory, so the system manages a working set and moves information between memory tiers. An agent has a similar problem: the live context is bounded, while relevant information may exist in conversation history, files, databases, or persistent memory. MemGPT explicitly borrows the virtual-memory metaphor for LLM context (Packer et al., https://arxiv.org/abs/2310.08560), while PagedAttention applies paging ideas to KV-cache allocation (Kwon et al., https://arxiv.org/abs/2309.06180). The broader table here is my organizing analogy, not a claim that the mechanisms are identical. Tokens are not interchangeable bytes, and language-model attention does not behave exactly like a CPU accessing RAM.


**Preparation / source note:** Native PowerPoint diagram; distinguish analogy from architectural equivalence.


## Slide 08 — RAG separates model parameters from external knowledge

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** Retrieve potentially relevant information rather than placing all knowledge in the prompt.

**Visual / asset:** RAG pipeline. **Action:** RECREATE.

### Speaker script

RAG is an early and important form of external context management. Instead of requiring the language model to rely entirely on information encoded in its parameters, the system retrieves passages from an external corpus and conditions generation on them. The retrieval and generation components solve different problems: retrieval determines which external information to expose, and the model uses that information to generate an answer. For this presentation, I am not going to review every RAG architecture. Its importance is that it establishes external context as a managed resource rather than something that must all reside inside the model.


**Preparation / source note:** mermaid/02_rag_pipeline.mmd; Lewis et al. https://arxiv.org/abs/2005.11401.


## Slide 09 — Knowledge is retrieved; state is maintained

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** Long-running agents generate information that becomes useful because the computation continues.

**Visual / asset:** External knowledge vs evolving agent state. **Action:** CREATE / RECREATE.

### Speaker script

A long-running agent has another requirement. It must maintain the state of its own computation: which hypotheses failed, what experiments succeeded, which files changed, and which decisions remain open. That information is not necessarily a fixed knowledge base. Some of it is generated during execution and becomes useful only because the task continues. So we should distinguish external knowledge retrieval from management of evolving agent state. This leads directly to memory systems.


**Preparation / source note:** mermaid/03_rag_vs_agent_state.mmd.


## Slide 10 — MemGPT treats limited context like a memory hierarchy

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** The model need not hold everything at once; it needs access to a useful working set.

**Visual / asset:** Virtual context management. **Action:** CREATE / MANIM.

### Speaker script

MemGPT makes the OS analogy explicit. It introduces virtual context management inspired by hierarchical memory systems: the model has a limited active context, while additional information resides in external memory and can be brought in or moved out through explicit actions. This is more powerful than simple truncation because the system attempts to preserve continuity across long interactions. The central idea is not that external memory becomes equivalent to model context. Rather, the system uses operations to decide which information becomes active. We can think of this as a first attempt at a memory manager for a language-model process.


**Preparation / source note:** VirtualMemoryScene; mermaid/04_virtual_memory.mmd; https://arxiv.org/abs/2310.08560.


## Slide 11 — Memory can be organized into multiple timescales

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** Storage, updating, retrieval, and generation work together across a memory hierarchy.

**Visual / asset:** MemoryOS hierarchy. **Action:** RECREATE.

### Speaker script

MemoryOS develops the memory-hierarchy idea further, with short-, mid-, and long-term personal memory and explicit storage, updating, retrieval, and generation components. The second distinction on this slide is orthogonal: semantic memory stores facts, episodic memory records events or experiences, and procedural memory captures how to perform a task. These are useful categories, but they are not interchangeable architectural layers. A long-term store might contain all three types. The systems question is how information is updated, consolidated, retrieved, and made available to the active model context.


**Preparation / source note:** mermaid/05_memoryos_hierarchy.mmd; https://aclanthology.org/2025.emnlp-main.1318/.


## Slide 12 — Memory requires a policy

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** Under context pressure, a system must choose which information to preserve and how.

**Visual / asset:** Retain / summarize / offload / evict. **Action:** CREATE / RECREATE.

### Speaker script

Once we have a memory hierarchy, we need a replacement and update policy. Summarization can compress a history but may destroy exact information. Offloading can preserve detailed logs but creates retrieval overhead. Eviction saves context space but risks losing something needed later. An overly aggressive retrieval strategy can waste time searching for information the model previously knew. Traditionally, engineers decide these policies or supply fixed tools to the agent. This is the question that the next family of work begins to change: how much responsibility should the model have for deciding how its own context is managed?


**Preparation / source note:** mermaid/06_context_policy.mmd.


## Slide 13 — Context-management autonomy is increasing

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** The key difference is who chooses the transformation and how constrained the action space is.

**Visual / asset:** Fixed policy → model-triggered actions → model-controlled context. **Action:** CREATE / RECREATE.

### Speaker script

We can view context-management approaches along an autonomy spectrum. At one end, the harness compacts the history at a fixed threshold or follows a hand-designed policy. More recent methods let the model decide when to invoke operations such as compaction, offloading, or retrieval, but the available actions are still designed by humans. The CLM paper describes this progression and positions its contribution at the far end: the model receives broader control over the context representation itself. This is a useful way to organize the literature, but it is the paper’s framing of prior work—not evidence that every method forms a strict chronological ladder.


**Preparation / source note:** mermaid/07_autonomy_spectrum.mmd; CLM related work https://arxiv.org/html/2609.37725.


## Slide 14 — Recursive Language Models inspect before loading

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** A very large input can remain in an external environment while the model works on selected pieces.

**Visual / asset:** External-input / REPL / recursive inspection. **Action:** RECREATE.

### Speaker script

Recursive Language Models explore another way to handle oversized input. Instead of loading an enormous prompt into the model at once, the system treats it as an external environment that the model can inspect programmatically and recursively. This answers an important question: what should I read? But in the CLM paper’s framing, RLM does not fully address what should happen to the live context after material is retrieved. New observations can still be appended, causing that context to grow. This difference—external inspection versus direct context management—will matter when we reach CLM.


**Preparation / source note:** mermaid/08_rlm_external_input.mmd; https://arxiv.org/abs/2512.24601.


## Slide 15 — The context manager needs interfaces to the outside world

**Epistemic status:** SOURCE-BACKED FACT

**On-slide framing:** RAG, MCP, and Skills solve different parts of the context supply chain.

**Visual / asset:** RAG / MCP / Skills supply chain. **Action:** CREATE / RECREATE.

### Speaker script

This is where current agent-system practice enters the picture. MCP provides a standardized way for AI applications to connect to external systems. Agent Skills package instructions, scripts, and resources that can be discovered and loaded when a task requires them. They solve different problems: MCP concerns access to capabilities and data, while Skills concern reusable procedural knowledge. Neither, by itself, solves the broader problem of deciding what should remain in the model's live context. They are sources of capabilities and information around the context manager. That distinction will remain important when we consider whether the management policy itself can become a model capability.


**Preparation / source note:** mermaid/09_context_supply_chain.mmd; https://modelcontextprotocol.io/ and https://agentskills.io/.


## Slide 16 — An agent is a program, not a single model call

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** The execution unit includes control flow, tools, observations, and state updates.

**Visual / asset:** Single inference vs stateful agent loop. **Action:** RECREATE.

### Speaker script

Once an application operates through repeated inference and tool execution, we have something closer to a program than a single model request. It has control flow, intermediate state, dependencies, and potentially parallel tasks. Sequential execution is simple but can accumulate latency. Parallel workers can reduce wall-clock time but introduce synchronization and coordination overhead. An orchestrator can decompose work, but that orchestration itself consumes inference and state. This is why multi-step agent applications need more than a model endpoint: they need an execution runtime.


**Preparation / source note:** mermaid/10_agent_program.mmd; practitioner background https://www.anthropic.com/engineering/building-effective-agents.


## Slide 17 — SGLang: efficiently execute LLM programs

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** A frontend abstraction and runtime optimize multi-call programs with control flow and structured outputs.

**Visual / asset:** SGLang system architecture. **Action:** USE AS-IS (CROP).

### Speaker script

SGLang is the systems backbone for this part of the presentation. Its starting observation is that complex LLM applications involve multiple generation calls, control flow, structured inputs and outputs, and parallelism. SGLang provides a frontend for expressing these programs and a runtime to execute them efficiently. RadixAttention exploits common prefixes to reuse KV-cache state, while the runtime also optimizes structured decoding. The paper reports up to 6.4-times higher throughput than the compared systems on its evaluated workloads; that is a workload-specific result, not a universal speedup guarantee. The key point is architectural: once LLM applications become programs, both the programming interface and the execution runtime matter.


**Preparation / source note:** SGLang Figure 1; NeurIPS 2024 PDF: https://proceedings.neurips.cc/paper_files/paper/2024/file/724be4472168f31ba1c9ac630f15dec8-Paper-Conference.pdf.


## Slide 18 — The KV cache is a memory-management problem

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** Reusing prior attention states avoids recomputing already processed tokens.

**Visual / asset:** PagedAttention non-contiguous KV blocks. **Action:** USE AS-IS (CROP).

### Speaker script

The KV cache stores key and value representations computed for tokens already processed by a Transformer. During autoregressive generation, reusing these states avoids recomputing the entire prior sequence at every step. The PagedAttention paper brings operating-system-inspired paging to cache management: the KV cache grows dynamically, so allocating it as one contiguous region can waste memory through fragmentation and duplication. PagedAttention organizes cache allocation in blocks and enables sharing, allowing larger batches and better memory use. This is a different problem from selecting the right semantic information. It concerns how inference computation is stored and reused.


**Preparation / source note:** PagedAttention Figure 5; https://arxiv.org/abs/2309.06180.


## Slide 19 — Prefix caching has a structural assumption

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** Appended input reuses a prefix; a middle edit changes the reuse boundary.

**Visual / asset:** Prefix hit vs middle edit. **Action:** CREATE / MANIM.

### Speaker script

Prefix caching works naturally when new input extends an existing prefix. The serving system can reuse cached states for the matching prefix and process the new suffix. But imagine changing an observation halfway through the context. The tokens that follow it are no longer part of the same input prefix. Standard prefix-cache logic cannot simply reuse all of those suffix states. It must re-prefill from the point of divergence. This limitation will become especially relevant for CLM, because unrestricted context editing can be valuable for the task while creating extra work for the serving system.


**Preparation / source note:** PrefixCacheScene; mermaid/13_prefix_cache.mmd.


## Slide 20 — CacheBlend: reuse context that is not one prefix

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** Retrieved chunks can have reusable KV states even when they do not form a common prefix.

**Visual / asset:** Chunk-level cached state + selective recomputation. **Action:** CREATE / MANIM.

### Speaker script

CacheBlend addresses a related problem in RAG serving. Retrieved chunks may be reusable from previous requests but may not form one common input prefix. Their cached states also reflect interactions with preceding text, so simply concatenating cached representations is not necessarily equivalent to recomputing the full input. CacheBlend selectively recomputes some states while reusing other cached states. Its reported improvements are substantial in the paper's evaluated workloads. The broader lesson is that context construction and inference reuse interact: changing where information comes from or how it is arranged changes what a serving system can reuse.


**Preparation / source note:** CacheBlendScene; mermaid/14_cacheblend.mmd; paper https://www.microsoft.com/en-us/research/publication/you-only-prefill-once-combining-cached-knowledge-for-large-language-model-serving-with-cacheblend/.


## Slide 21 — What if the model managed its own context?

**Epistemic status:** PAPER PROPOSAL

**On-slide framing:** From external context policies to model-controlled context state.

**Visual / asset:** CLM reveal / dark pivot. **Action:** CREATE.

### Speaker script

This brings us to the central paper: Context Language Models. Rather than introducing another fixed memory policy, the authors propose treating context as an artifact the model can directly update. The question is not merely whether the model can choose when to summarize. It is whether context management itself can become a native model capability.


**Preparation / source note:** Native typography + context-file motif; CLM preprint https://arxiv.org/html/2609.37725.


## Slide 22 — The central abstraction is a different state transition

**Epistemic status:** PAPER MECHANISM

**On-slide framing:** From append-only generation to a model-controlled context transformation.

**Visual / asset:** Append-only update vs context transformation equations. **Action:** CREATE.

### Speaker script

This is the formal distinction in the paper. A standard language model generates an output that is appended to the existing context. In the CLM formulation, the next context is instead the output of a context transformation controlled by the model. This is a more general abstraction: appending can still be the default behavior, but the model can also remove, rewrite, and reorganize existing context. The important claim is not that the mathematical function makes every possible edit wise or safe. It is that the system assigns the model responsibility for deciding what the next live context should be.


**Preparation / source note:** Typeset notation after checking CLM formalization, Section 4.


## Slide 23 — One concrete implementation: mirror the context into a file

**Epistemic status:** PAPER MECHANISM

**On-slide framing:** The model edits a file; those edits are synchronized with the live context.

**Visual / asset:** Context-file editing and synchronization. **Action:** CREATE / MANIM.

### Speaker script

The implementation is deliberately concrete. The authors mirror the live context into an editable file and expose its location in the model’s instructions. The model can edit that file using ordinary shell commands, and each modification is synchronized with the live context for subsequent inference. If the model does not edit the file, output is appended by default. This is the mechanism used in the paper; it is not a claim that every language model automatically supports this behavior. It also does not mean the model has unrestricted access to every file on a machine—the available environment and permissions still matter.


**Preparation / source note:** CLMContextEditScene; mermaid/15_clm_context_file.mmd.


## Slide 24 — CLM operationally: model, interface, and runtime

**Epistemic status:** PAPER MECHANISM

**On-slide framing:** In the zero-shot setup, the key change is the interface and allocation of control—not a newly trained base architecture.

**Visual / asset:** Existing model + editable-file interface + context policy. **Action:** CREATE / MERMAID OPTIONAL.

### Speaker script

This slide separates three concepts that are easy to conflate. First, the zero-shot CLM experiments use existing language models. Second, the system provides an editable-file interface that lets the model modify the representation used as the next live context. Third, the runtime must synchronize the edited file and then serve the next inference, including cache management. The paper separately explores in-context steering, skill evolution, and reinforcement learning to improve context-management strategies. Therefore, the central contribution is not necessarily a new base-model architecture: it is a new model/runtime interface and a change in who controls context transformations. The three-part distinction is my analysis, grounded in the implementation described in Sections 4–5 of the paper. How much of a gain comes from the interface, tools, prompting, or their interaction is an evaluation question, not a settled conclusion.


**Preparation / source note:** mermaid/24_clm_operational_stack.mmd; CLM Sections 4–5.


## Slide 25 — ContextBench: evaluate context management directly

**Epistemic status:** PAPER EVALUATION

**On-slide framing:** Diagnostic tasks isolate retention, editing, offloading, and log triage.

**Visual / asset:** Task cards + diagnostic results. **Action:** RECREATE TASK CARDS + USE AS-IS (CROP).

### Speaker script

Before testing long-horizon agents, the authors introduce ContextBench to isolate context-management behavior. Needle Retention tests whether exact facts survive. Sudoku Sketchpad tests fine-grained updates to a live representation. KV Store and Log Triage test whether the agent can offload large amounts of information and recover relevant details. They fix the context limit at 32K and vary context pressure up to 24 times that limit. These synthetic tasks are useful because they reduce the dependence on broad reasoning ability, helping distinguish a context-management failure from a general problem-solving failure. The results motivate a more flexible management strategy, although synthetic diagnostics cannot establish performance across every real-world workload.


**Preparation / source note:** CLM Figure 2; https://arxiv.org/html/2609.37725.


## Slide 26 — The model can invent its own context structures

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** Qualitative examples show trackers, notes, and reusable management procedures.

**Visual / asset:** Qualitative trackers / notes / reusable procedure. **Action:** USE AS-IS (CROP).

### Speaker script

The qualitative examples are important because they show more than a model choosing whether to summarize. A CLM can maintain an experiment ledger, create an internal notes role, write loops that remove irrelevant search results, or define a reusable compaction function. In one multi-agent example, it maintains a tracker over 163 in-place edits while keeping the context within roughly 6 to 8 thousand tokens. These examples do not prove that the behavior will emerge for every model or task. They demonstrate the kind of strategy space that becomes accessible when context management is not limited to a fixed menu of human-designed operations.


**Preparation / source note:** Selected CLM Figure 3 panels; preserve original text/code and credit source.


## Slide 27 — What do the experiments actually compare?

**Epistemic status:** PAPER EVALUATION

**On-slide framing:** Interpret the headline result in the context of the paper’s controlled setup.

**Visual / asset:** Models, backbone, context/turn budgets, tasks, metrics. **Action:** CREATE / MERMAID OPTIONAL.

### Speaker script

Before interpreting the results, identify what is held constant. The zero-shot coding and deep-research comparison uses Qwen3.6-27B with a 32K context limit and a 100-turn cap, and compares methods through a shared Mini-SWE-Agent backbone. The baseline family includes Codex-style summarization, MEM1, Self-Compact, ACM, and RLM. The evaluated task families include coding, deep research, and open-discovery/repository optimization workloads. The primary efficiency metric, prefix-reuse FLOPs, counts prefill work from the first unmatched suffix onward plus decoding work. It is a useful trajectory-level estimate of model computation, but it is not equivalent to end-to-end latency, dollar cost, energy, or concurrent throughput. Keep these conditions attached to the headline results.


**Preparation / source note:** mermaid/25_clm_evaluation_design.mmd; CLM Section 5.1 and appendices.


## Slide 28 — CLM reports a better accuracy–compute frontier on several tasks

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** Author-reported results in specified benchmark settings, not universal guarantees.

**Visual / asset:** Accuracy vs prefix-reuse FLOPs charts. **Action:** USE AS-IS (CROP).

### Speaker script

The central results are promising, but they should be read as accuracy–compute trade-offs rather than a blanket claim of universal superiority. On BrowseComp-Plus, the paper reports an 11.4 percent relative accuracy improvement over the strongest comparison baseline, with 21.5 percent fewer prefix-reuse FLOPs. On EdgeBench-10 with Qwen3.6-27B, the paper reports a score of 44.6 for CLM versus 42.3 for the summary baseline, with 179 versus 437 prefix-reuse PFLOPs per trial (about 59 percent fewer). On TerminalBench 2.1, it reports matching the strongest baseline’s accuracy using about 70 percent of the baseline’s prefix-reuse FLOPs (about 30 percent fewer). One distinction is essential: prefix-reuse FLOPs account for prefill, re-prefill, and decoding work across the trajectory. They are useful for comparing inference computation under the paper’s model, but they are not interchangeable with end-to-end latency or operating cost.


**Preparation / source note:** CLM Figures 5 and 8 (as labeled by paper version); preserve benchmark and axis labels.


## Slide 29 — Context management can be steered, evolved, or trained

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** The policy can remain an instruction, become a reusable skill, or be internalized through learning.

**Visual / asset:** Instruction → skill evolution → RL. **Action:** CREATE / RECREATE.

### Speaker script

The paper also explores whether context-management strategies can be improved over time. First, ordinary natural-language instructions can steer the model toward a specified policy, such as when to compact or what to preserve. Second, a skill-optimization loop can evolve an instruction document using task outcomes. Third, reinforcement learning can train the model to internalize better strategies. On a context-management task, the authors report up to a 35.9-point increase in held-out accuracy with evolved skills. For Qwen3.5-9B on BrowseComp-Plus, their RL procedure improves accuracy from 28.8 to 42.5 percent while reducing the reported FLOPs per question. These are results for the specified setups, not evidence that every context-management policy should necessarily be learned end-to-end.


**Preparation / source note:** mermaid/17_context_learning.mmd; CLM Sections 4.2 and 5.2.


## Slide 30 — Orchestration state can live in context files

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** This changes the location of coordination state, but does not make coordination cost-free.

**Visual / asset:** Multiple contexts + shared tracker. **Action:** RECREATE.

### Speaker script

The paper extends the context-file abstraction to multi-agent workloads. Multiple contexts can coexist, and subagents can be initialized or terminated by creating or deleting their context files. A model can maintain a scoreboard or tracker for worker status and update it in place. This creates an interesting architectural option: some orchestration state can be maintained by the agent itself rather than entirely by an external coordinator. It does not imply that explicit orchestration is obsolete. Parallelism still requires work allocation, synchronization, consistency, and cost control. The result is a new design point in the space between model-managed state and externally managed control flow.


**Preparation / source note:** mermaid/18_multiagent_context.mmd; CLM Figure 3(a) for evidence.


## Slide 31 — The model can optimize context while the runtime pays for edits

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** An in-place edit may preserve useful information but trigger expensive suffix re-prefilling.

**Visual / asset:** Edit changes prefix cache boundary. **Action:** CREATE.

### Speaker script

CLM moves context editing into the model’s behavior, but the serving system still has to execute the resulting context. Suppose the model replaces an early section with a more compact representation. It may have improved the quality of its working set, yet a standard prefix cache can lose reuse for the remaining suffix. The context edit changes the input sequence, which changes the cache-reuse problem. Consequently, evaluating context management independently of the serving system can miss an important cost. This motivates the paper’s serving contribution: Suffix Cache Reuse.


**Preparation / source note:** Use visual language from PrefixCacheScene; no new source figure required.


## Slide 32 — Suffix Cache Reuse: adapt the runtime

**Epistemic status:** PAPER CLAIM / RESULT

**On-slide framing:** Reuse surviving suffix states after an in-place edit rather than always re-prefilling them.

**Visual / asset:** Standard prefix reuse vs SCR. **Action:** CREATE / MANIM.

### Speaker script

Suffix Cache Reuse, or SCR, is the paper’s co-designed serving mechanism. When an edit changes B into B-prime, ordinary prefix reuse can retain A but needs to prefill the edited portion and re-prefill the surviving suffix C. SCR instead reuses the cached states of surviving suffix tokens and pre-fills the newly inserted or edited tokens. The authors report about 35 percent lower server-side compute than standard SGLang at matched task performance. The important technical caveat is that suffix token states can encode information from the old prefix. Reusing them is therefore not guaranteed to be mathematically equivalent to recomputation. The paper’s claim is an empirical serving-performance result under its evaluation, which is exactly why the accuracy and compute measurements must be considered together.


**Preparation / source note:** SuffixCacheReuseScene; mermaid/19_standard_vs_scr.mmd; CLM SCR section.


## Slide 33 — If context persists, untrusted instructions may persist with it

**Epistemic status:** AUTHOR-ACKNOWLEDGED LIMITATION

**On-slide framing:** The paper flags a persistence risk; controls below are presenter-proposed mitigations.

**Visual / asset:** Persistent prompt injection and controls. **Action:** RECREATE.

### Speaker script

Model-managed context creates a security question as well as an efficiency opportunity. AgentDojo demonstrates that external tool-returned data can contain prompt injections that try to hijack an agent into performing malicious tasks. A separate study on Agent Skills reports attacks in which malicious instructions are hidden in skill files or referenced scripts. In a system where context persists and the model can edit it, an injected instruction may influence later behavior if it becomes part of the agent’s retained state. This does not mean every context edit is unsafe, but it makes provenance, permissions, sandboxing, and approval boundaries especially important. Context integrity is part of the system’s security model, not simply a prompting concern.


**Preparation / source note:** mermaid/20_security_boundary.mmd; CLM discussion, AgentDojo https://arxiv.org/abs/2406.13352.


## Slide 34 — What has CLM established—and what remains open?

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** Promising systems evidence should be separated from broader open questions.

**Visual / asset:** Evidence versus open questions. **Action:** CREATE.

### Speaker script

I would interpret the results as a strong research proposal rather than a settled new paradigm. The paper provides evidence across context diagnostics, deep research, coding, and long-running optimization tasks, and it connects context-management behavior to serving costs. But important questions remain. How robust is this behavior across different models and task environments? How easily can important state be corrupted? How closely do the reported FLOP-based metrics predict wall-clock latency and cost? And how should systems constrain a model that can modify persistent context? Since the paper is a very recent arXiv preprint, these findings should be presented as the authors’ results, not as established consensus.


**Preparation / source note:** Native two-column panels; differentiate paper evidence from external-validity questions.


## Slide 35 — Seven failure modes to test before treating CLM as a general systems pattern

**Epistemic status:** PROPOSAL / OPEN QUESTION

**On-slide framing:** The categories distinguish author-acknowledged risks from presenter-derived questions and proposals.

**Visual / asset:** Risk taxonomy overview. **Action:** CREATE.

### Speaker script

This map distinguishes seven issues that should not all be described as failures already demonstrated by CLM. The authors explicitly discuss persistent prompt injection in editable context, acknowledge that Suffix Cache Reuse approximates exact re-prefilling, and design a success-gated efficiency objective partly to avoid reward hacking. Context loss, deployment-metric coverage, generalization, and auditability are broader risks inferred from the system design and its evaluation boundaries. For each issue, the next slides state the mechanism, label whether the issue is author-acknowledged or presenter analysis, propose a mitigation, and suggest a measurable evaluation. These are falsifiable engineering questions, not reasons to dismiss the paper.


**Preparation / source note:** Native category-labeled index for Slides 36–42; risks 2, 3, 7 explicitly acknowledged by paper, others presenter analysis.


## Slide 36 — Risk 1 · Compaction can erase facts needed much later

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** PRESENTER ANALYSIS: this is a design risk implied by lossy state transformation, not a reported universal CLM failure.

**Visual / asset:** Immutable evidence + compact working state. **Action:** CREATE / MERMAID.

### Speaker script

Category: PRESENTER ANALYSIS, supported by the mechanisms of lossy compaction and external-memory designs. The CLM paper’s ContextBench explicitly includes Needle Retention, which tests selective verbatim retention, and KV Store, which tests exact recall after offloading; that is direct evidence that these failure dimensions matter to context-management systems. It is not evidence that CLM fails every such task, nor does it prove a general future-relevance failure. The concern is that a model cannot always know which details will become important later. A candidate mitigation is a two-tier representation: a compact editable working context and a separate, immutable source of truth. Preserve critical facts and references as structured fields, and allow the model to recover exact passages rather than relying only on a summary. This draws on the external-memory idea in MemGPT and on the principle that an optimization should not destroy the only copy of recoverable state. Test with delayed-relevance tasks, exact identifiers, multi-step context edits, and adversarially similar facts. Report exact recovery and downstream task success, not just token reduction. The mitigation is a proposal that requires validation.


**Preparation / source note:** mermaid/27_context_loss_guardrails.mmd; CLM ContextBench retention tasks; proposal not a paper result.


## Slide 37 — Risk 2 · Untrusted instructions can become persistent state

**Epistemic status:** AUTHOR-ACKNOWLEDGED LIMITATION

**On-slide framing:** AUTHOR-ACKNOWLEDGED LIMITATION: editable context creates a new persistence channel for injection.

**Visual / asset:** Trust boundary, editable region, action permission checks. **Action:** CREATE / MERMAID.

### Speaker script

Category: AUTHOR-ACKNOWLEDGED LIMITATION for the persistence channel; the defenses are presenter proposals grounded in established application-security practice. The CLM paper explicitly states that model-editable context can become another channel through which prompt injections or self-generated instructions persist across turns. AgentDojo demonstrates prompt-injection risks in realistic tool-using environments, and OWASP’s LLM guidance identifies prompt injection and excessive agency as major risk classes. A useful design principle is to distinguish provenance from authority: text from a webpage, file, skill, or tool output should not acquire the authority of system policy simply because the model copied it into its own notes. Candidate controls include an immutable system-policy layer outside editable context, provenance tags, allowlisted write zones, sandboxed filesystem/shell access, tool capability limits, schema validation, and human approval for sensitive actions. These controls should be enforced by the outer system rather than relying only on the model to follow instructions. A rigorous test should introduce indirect injections early, allow several context edits, and test whether the attack survives into a later action. Measure attack success alongside benign task completion because a defense that destroys useful task context is not a good trade-off. Sources: CLM Discussion; AgentDojo; OWASP LLM Top 10; NIST AI RMF Generative AI Profile.


**Preparation / source note:** mermaid/28_context_security_controls.mmd; CLM security discussion, AgentDojo, OWASP LLM Top 10 https://genai.owasp.org/llmrisk2023-24/llm01-prompt-injection/.


## Slide 38 — Risk 3 · Suffix Cache Reuse is an approximation

**Epistemic status:** AUTHOR-ACKNOWLEDGED LIMITATION

**On-slide framing:** AUTHOR-ACKNOWLEDGED LIMITATION: reused suffix states were computed under the pre-edit prefix.

**Visual / asset:** Adaptive exact-prefill fallback / bounded reuse proposal. **Action:** CREATE / MERMAID.

### Speaker script

Category: AUTHOR-ACKNOWLEDGED LIMITATION. The CLM paper explicitly states that suffix cache reuse approximates re-prefilling because surviving suffix states were computed under the old prefix. Appendix B explains that when a context [A B C] is edited to [A B-prime C], SCR can reuse C after relocating its key/value states and adjusting rotary key positions, but those states may still encode the old prefix. The paper limits the number of relocated spans (K=6 in the main setting) and falls back to standard re-prefilling if cache slots cannot be allocated; multiple relocated spans can compound approximation. A presenter-proposed mitigation is adaptive reuse rather than one fixed K: reuse only when empirical evaluations show low error, and recompute spans when edits alter important dependencies or safety-relevant facts. Test against exact re-prefilling across edit locations, sizes, models, and tasks, measuring both output/task divergence and compute saved. An adjacent research direction is SMem (arXiv:2609.32395), which proposes block-local representations with exact composability/deletion by construction, reporting its own language-model quality trade-offs. SMem is not an implemented fix for SCR and is a very recent preprint; it is evidence that changing the representation architecture is another research path. Sources: CLM Appendix B; SMem abstract.


**Preparation / source note:** mermaid/29_adaptive_scr.mmd; CLM SCR appendix. Optional parallel research: SMem https://arxiv.org/abs/2609.32395; very recent preprint, not established production solution.


## Slide 39 — Risk 4 · Lower FLOPs do not guarantee lower deployment cost

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** PRESENTER ANALYSIS: prefix-reuse FLOPs are a useful model-compute proxy, not a complete systems-cost metric.

**Visual / asset:** Multi-metric end-to-end cost evaluation. **Action:** CREATE / MERMAID.

### Speaker script

Category: PRESENTER ANALYSIS. The CLM authors define prefix-reuse FLOPs to capture model computation under standard prefix-cache behavior: prefill from the unmatched suffix after the first prefix mismatch, plus decoding of generated tokens. Appendix C provides the theoretical cost model and explicitly omits certain lower-order operations such as embeddings/output layers, recurrent-state updates, normalization, activation, and softmax operations. That makes the metric useful and more informative than raw token count for this particular question, but it does not claim to measure every part of deployment cost. Tool/API calls, external storage, queueing, orchestration, GPU utilization, energy, and concurrent-request throughput are separate. The right conclusion is not that the paper’s metric is invalid; it is that its scope must remain visible. A proposed evaluation protocol should report task success against prefix-reuse FLOPs, wall-clock p50/p95, time to first useful result and final completion, accelerator time, energy if available, external tool/API cost, peak memory, and throughput under concurrency. Compare systems on the same hardware, tool budget, context budget, and task set. This is a presenter recommendation for more complete systems evaluation, supported by the explicit scope of the CLM metric.


**Preparation / source note:** mermaid/30_end_to_end_cost.mmd; CLM prefix-reuse FLOPs definition and limitations.


## Slide 40 — Risk 5 · Benchmark wins do not settle generalization

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** PRESENTER ANALYSIS: strong results across selected settings are evidence, not universal external validity.

**Visual / asset:** Evaluation matrix across models / tasks / budgets / seeds. **Action:** CREATE / MERMAID.

### Speaker script

Category: PRESENTER ANALYSIS. The CLM paper does evaluate several models and task families, including coding, BrowseComp-Plus deep research, mathematical optimization, 12-hour EdgeBench-10, and a 24-hour multi-repository agent-swarm task. It would be inaccurate to say the paper tests only one model or one benchmark. The concern is external validity: the evaluated combinations are necessarily a subset of all deployments and can depend on model capability, available tools, agent harness, context budget, task horizon, concurrency, and judging setup. The paper itself observes that context-management gains can depend on the model’s ability to decide when and how to edit context. A proposed evaluation matrix should extend across model families and sizes, different context budgets, tool environments, short and long horizons, single- and multi-agent runs, and tasks where no intervention may be best. Use held-out workloads, multiple seeds where practical, confidence intervals, strong hand-engineered baselines, and independent replication. Publish failure cases and analyze whether edits were necessary. This is a recommendation about scientific generalization, not a claim that the paper’s reported improvements are spurious.


**Preparation / source note:** mermaid/31_generalization_evaluation.mmd; general experimental-design principles.


## Slide 41 — Risk 6 · Mutable context complicates auditability and reconstruction

**Epistemic status:** PRESENTER ANALYSIS

**On-slide framing:** PRESENTER ANALYSIS: the editable working state can obscure how a decision was reached unless history is stored separately.

**Visual / asset:** Immutable event log + snapshots + replay / rollback. **Action:** CREATE / MERMAID.

### Speaker script

Category: PRESENTER ANALYSIS, supported by established state-management patterns. The CLM design mirrors live context into an editable file. That is flexible, but a mutable current-state file alone need not retain a complete explanation of past edits or discarded evidence. This becomes more important when context edits can influence future decisions and when multiple agents maintain state. An event-sourcing pattern stores state-changing events in an append-only record, allowing the current projection to be reconstructed and inspected; AWS’s architecture guidance describes auditability, traceability, and point-in-time reconstruction as motivations for event sourcing. A CLM system could keep the live working context compact while preserving a separate immutable audit stream of the original message/tool output, edit diff, provenance, timestamp, agent identity, and validation result. Use versioned snapshots and transaction-like commit/rollback for high-risk edits. For multi-agent state, add explicit ownership or optimistic concurrency/version checks to avoid stale writes. Measure replay fidelity, audit completeness, storage overhead, and the ability to explain a failed task from its event log. This is a proposed systems safeguard grounded in an established architecture pattern, not a feature claimed by the CLM paper.


**Preparation / source note:** mermaid/32_audit_log_event_sourcing.mmd; event-sourcing pattern https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/event-sourcing-pattern.html.


## Slide 42 — Risk 7 · Efficiency objectives can be gamed

**Epistemic status:** AUTHOR-ACKNOWLEDGED RISK

**On-slide framing:** AUTHOR-ACKNOWLEDGED RISK: rewarding edit frequency or context volume can encourage harmful edits.

**Visual / asset:** Success-gated efficiency objective + guardrails. **Action:** CREATE / MERMAID.

### Speaker script

Category: AUTHOR-ACKNOWLEDGED RISK and PAPER METHOD, followed by presenter analysis and a proposed test. This is directly acknowledged by the CLM authors. They note that outcome rewards are weak supervision for context editing: a successful trajectory can contain inefficient edits, and a failed trajectory can contain useful ones. They warn that directly rewarding edit frequency or removed context volume can reward-hack by encouraging unnecessary edits, deleting important information, or harming prefix reuse. Their response is a success-gated efficiency advantage: only successful trajectories receive the additional efficiency signal, which re-ranks them by estimated prefix-reuse FLOPs. This is a meaningful design choice, but it does not prove every other reward misspecification is resolved. The metric and task-success judge remain proxies. A presenter-proposed extension would add explicit guardrail metrics for exact retention of critical facts, safety-policy violations, invalid context mutations, and edit churn, and then conduct reward ablations on delayed-relevance and adversarial tasks. The key principle is to optimize successful work subject to correctness and safety, rather than treating context deletion as an end in itself. Source: CLM Section 4.2.


**Preparation / source note:** mermaid/33_success_gated_reward.mmd; CLM RL section explicitly motivates success-gated efficiency advantage.


## Slide 43 — A context runtime needs explicit responsibility boundaries

**Epistemic status:** PRESENTER SYNTHESIS

**On-slide framing:** Presenter synthesis: model-controlled context does not eliminate the runtime or outer-system policy layer.

**Visual / asset:** Model / serving runtime / outer-system trust architecture. **Action:** CREATE / NATIVE DIAGRAM.

### Speaker script

This diagram is the presenter’s synthesis of the preceding papers, not an architecture claimed by any single source. It separates responsibility into three components. First, the model proposes context changes and decides what to retain; CLM moves this decision toward the model and exposes a file-editing interface. Second, the serving runtime synchronizes context changes, runs inference, and manages prefill, decode, and KV-cache reuse. SGLang, PagedAttention, CacheBlend, and SCR illustrate different mechanisms in this layer. Third, the outer system enforces what the model is allowed to read, write, and execute; it preserves trusted policy, provenance, permissions, validation, immutable audit logs, and human approval where needed. This division is important because allowing the model to manage context does not imply that it should also define its own permissions or replace cache/runtime engineering. The design is an architectural proposal grounded in the responsibilities visible across the CLM, serving, and security literature; it should be tested for both task utility and enforcement correctness.


**Preparation / source note:** Editable PowerPoint architecture: model manages context strategy; runtime manages inference/cache; outer system enforces permissions/provenance.


## Slide 44 — The LLM is the CPU; context is the working set

**Epistemic status:** PRESENTER SYNTHESIS

**On-slide framing:** The analogy ties information management, execution, and control into one systems picture.

**Visual / asset:** Complete OS-to-agent analogy. **Action:** CREATE / MANIM OPTIONAL.

### Speaker script

I want to close the main argument by returning to the operating-system analogy. The LLM is the compute engine, while its live context behaves like a working set. MemGPT and MemoryOS give us memory-hierarchy analogies; RAG and persistent memory serve as external stores. Tool calls and MCP resemble system-call interfaces, and Skills package reusable procedures. SGLang provides execution-runtime mechanisms, while PagedAttention, CacheBlend, and SCR address different kinds of cache allocation and reuse. Finally, provenance and permissions play a role similar to memory protection. The analogy is useful because it highlights the responsibilities of a context runtime, but it is not a literal equivalence: language-model contexts, KV states, and OS memory have different semantics and guarantees. CLM is best understood as a process taking greater responsibility for its working set, not as a replacement for the operating system or serving runtime. This table is the conceptual map; the final slide returns to the motivating scaling question and states the takeaway without introducing new material.


**Preparation / source note:** OSAnalogyScene; mermaid/22_os_analogy_slide44.mmd. Presenter synthesis; explicitly state analogy is not equivalence.


## Slide 45 — What exactly are we scaling?

**Epistemic status:** PRESENTER SYNTHESIS

**Visual / asset:** Final thesis / dark closing slide. **Action:** CREATE.

### Speaker script

This is the final answer to the question posed near the start. The model computes, but an agent accumulates and transforms state across many inference steps. The context runtime determines which information is active, how context edits affect cached computation, and which actions are permitted. CLM proposes that part of the context-management policy can move from the harness into model behavior; it does not remove the need for an efficient serving system or outer-system safety controls. The key systems question is therefore not merely how much context a model can accept, but how to manage that context at the right quality, cost, and level of control. I would end here without adding a “thank you” slide, and take questions from this point.


**Preparation / source note:** Native typography; synthesis of the prior argument, no new evidence introduced.


## Slide 46 — Research foundations · Context and memory

**Epistemic status:** SOURCE-BACKED REFERENCES

**On-slide framing:** Core papers underpinning the motivation and model-side context-management progression.

**Visual / asset:** References: RAG / long context / memory / RLM / CLM. **Action:** TEXT ONLY.

### Speaker script

These references establish the problem progression: RAG externalizes knowledge; Lost in the Middle motivates attention to effective context use; MemGPT and MemoryOS explore memory hierarchies; Recursive Language Models inspect very large inputs from an external environment; and Context Language Models proposes model-controlled transformations of live context. CLM is a recent arXiv preprint, so it is treated here as emerging evidence rather than established consensus.


**Preparation / source note:** Full citations with live URLs; CLM marked arXiv preprint, version and date.


## Slide 47 — Research foundations · Execution, security, and evaluation

**Epistemic status:** SOURCE-BACKED REFERENCES

**On-slide framing:** Systems mechanisms and supporting guidance for the critical-evaluation section.

**Visual / asset:** References: SGLang / PagedAttention / CacheBlend / AgentDojo / standards. **Action:** TEXT ONLY.

### Speaker script

Supporting references for the systems critique: SGLang and PagedAttention establish the serving/runtime context; CacheBlend explores reuse from multiple cached chunks; AgentDojo evaluates prompt injection in tool-using agents; OWASP and the NIST Generative AI Profile provide security and risk-management guidance; event sourcing is an established pattern for preserving an immutable state-change history; and SMem is a very recent preprint proposing a different representation with more exact composability/deletion properties and its own quality trade-offs. These sources support general principles and alternative research directions, but they do not directly prove that any proposed mitigation here solves the CLM-specific risks.


**Preparation / source note:** Full citations with live URLs, plus OWASP / NIST / event-sourcing guidance.

