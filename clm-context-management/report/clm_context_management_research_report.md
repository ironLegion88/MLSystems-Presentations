# Context as a First-Class Systems Resource

## A Critical Study of Context Language Models, Agent Memory, Inference Efficiency, and Trustworthy Context Runtimes

**Research report | ML Systems | October 2026**  
**Author:** [Student name]  
**Institution:** Ashoka University  
**Document type:** Critical literature synthesis and research proposal; no original experiments are claimed.

---

## Abstract

Long-running language-model agents do not merely process inputs and generate outputs: they accumulate observations, invoke tools, revise plans, coordinate subagents, and repeatedly reconstruct the information needed for their next action. Consequently, their performance depends not only on model quality or context-window size, but also on a policy for managing an evolving working state. *Context Language Models* (CLMs; Shao et al., 2026) propose making this policy a native model capability by exposing the live context as an editable file. The authors report improved task performance and lower prefix-reuse inference FLOPs against several context-management baselines, demonstrate in-context and reinforcement learning of context-management strategies, and introduce Suffix Cache Reuse (SCR) to reduce recomputation after context edits [1].

This report situates CLM alongside retrieval-augmented generation, MemGPT, MemoryOS, Recursive Language Models, SGLang, PagedAttention, CacheBlend, and work on prompt injection. It separates **published findings**, **interpretations grounded in system mechanisms**, and **unvalidated proposals**. Our analysis identifies seven research questions around irreversible information loss, persistence of untrusted instructions, approximate cache reuse, incomplete cost metrics, transfer and generalization, auditability, and optimization incentives. We propose a *trusted context runtime* that permits model-directed context updates while enforcing immutable instruction authority, provenance-aware state, recoverable history, capability-scoped tool access, and cache-validity controls. We then specify a reproducible evaluation plan, ablations, and failure criteria. Our conclusion is not that context autonomy should be rejected, but that model autonomy and system guarantees are complementary: **the model may optimize what belongs in working context, while the runtime must enforce what cannot be forgotten, trusted, or executed without authorization.**

**Keywords:** context engineering; language-model agents; memory management; KV cache; prefix caching; prompt injection; ML systems; agent runtimes.

## 1. Introduction: What Are We Scaling?

Much of ML systems research asks how to scale a well-defined computation: model parameters, training throughput, batch size, inference tokens per second, or GPU utilization. Long-running agents introduce a related but distinct question. A single task may produce hundreds or thousands of interactions, including tool outputs, intermediate hypotheses, failed attempts, user constraints, code revisions, and subagent messages. The agent must decide which of these belong in its next model input. This is a dynamic *working-set selection* problem.

A nominally large context window does not fully solve it. Liu et al. show that models may use relevant text less reliably when it appears in the middle of a long input [5]. Larger windows can also increase memory pressure and inference work. External retrieval helps acquire information, but it does not automatically manage an agent's accumulated interaction history. The distinction is between **capacity** (what fits), **utilization** (what the model uses), **selection** (what is admitted or retained), and **execution** (what it costs to process the selected state).

Shao et al. [1] shift part of context selection from predefined application policies to the language model itself. This reframes context as an artifact the model can revise rather than an append-only record the application continually repackages. The opportunity is adaptive compression, retrieval, and state organization. The corresponding challenge is that context decisions affect future knowledge, inference-cache validity, and the boundary between trusted instructions and untrusted observations.

**Research question.** Under what technical conditions can model-directed context management improve quality and efficiency without weakening the correctness, security, and observability guarantees needed for reliable agents?

**Scope and epistemic status.** This is a critical review and design proposal, not a report of independently reproduced experiments. Results attributed to prior papers are cited; architecture choices, hypotheses, and proposed measurements are our synthesis. Numerical comparisons across different publications are not treated as controlled cross-paper benchmarks.

## 2. A Systems Taxonomy of Context

### 2.1 Context has three dimensions

We propose separating three questions that are frequently conflated:

1. **What is context?** Task instructions, user constraints, conversation history, retrieved documents, tool observations, procedural skills, intermediate decisions, and durable memories.
2. **How is it managed?** Append-only history, truncation, scheduled summarization, retrieval, hierarchical memory, programmatic decomposition, selective editing, or learned policies.
3. **Where is control exercised?** Inside the model's action policy, by an application harness, or in a trusted serving and execution runtime.

These dimensions form a design space. For example, RAG changes *what enters* the context; MemGPT coordinates *what moves between memory tiers*; CLM changes *who may rewrite the live context*; and SGLang changes *how previously computed context is reused*. They are complementary rather than interchangeable.

### 2.2 Four state categories

For the remainder of this report, we distinguish: (i) **authoritative instructions**, whose priority is determined outside model-editable data; (ii) **working context**, the active information supplied to the next model call; (iii) **durable evidence**, such as immutable source material, tool traces, and user decisions; and (iv) **serving state**, including KV caches and attention or recurrent state. A context-management design can modify one category without obtaining authority over the others.

This distinction clarifies the operating-system analogy. The LLM resembles a policy-producing compute process, but not a complete operating-system kernel. A deployable runtime also requires authorization, storage, isolation, scheduling, recovery, and accounting. The analogy is explanatory, not a literal equivalence between tokens and physical memory pages.

## 3. Related Literature: What Each Work Actually Solves

### 3.1 Retrieval and long-context utilization

**Retrieval-Augmented Generation (RAG).** Lewis et al. combine a parametric generator with a non-parametric document index and a learned retriever; their RAG-Sequence and RAG-Token formulations differ in the granularity at which retrieved documents condition generation [2]. RAG allows a model to consult external information without storing every fact in its weights. However, retrieving relevant evidence is distinct from determining whether an agent should retain a prior plan, completed step, or abandoned hypothesis across many interactions.

**Lost in the Middle.** Liu et al. systematically vary the location of relevant evidence in long inputs. On tested models and tasks, accuracy often falls when the necessary evidence is placed in the middle rather than at the beginning or end [5]. This establishes an empirical gap between input capacity and information utilization, but does not itself establish that any one context-editing method resolves it. Different model generations and tasks may show different position effects.

### 3.2 External memory and programmable interaction

**MemGPT.** Packer et al. adapt the operating-system virtual-memory analogy to language models. The system manages a hierarchy involving active context and external recall/archival storage and uses control-flow mechanisms that allow memory operations between user-facing turns [3]. Its central contribution is virtual context management, not merely summarization. CLM belongs to the same lineage but differs in exposing the evolving live context itself as a general-purpose editable file rather than a fixed hierarchy or bounded editable blocks.

**MemoryOS.** Kang et al. organize short-term, mid-term, and long-term personal memory through storage, updating, retrieval, and generation modules [9]. Short-to-mid-term updates use a dialogue-chain FIFO mechanism; mid-to-long-term updates use segmented-page organization. Their LoCoMo results support the utility of explicit memory structure for long conversations, but they cannot be compared numerically with CLM's coding and deep-research benchmarks because the tasks, models, and metrics differ.

**Recursive Language Models (RLMs).** Zhang et al. place large input data in an external REPL-accessible environment and allow the model to inspect, transform, and recursively process selected portions [4]. This addresses how to compute over inputs far larger than the active model window. CLM addresses the ongoing maintenance of the active context, including the interaction history created while performing such analysis. A useful hybrid would employ RLM-style processing for large external corpora and CLM-style state management for the conclusions and pending work.

### 3.3 Inference-serving systems

**PagedAttention and vLLM.** Kwon et al. [6] address memory fragmentation and allocation inefficiencies for transformer KV caches by mapping logical token blocks to noncontiguous physical storage, enabling sharing and improved throughput. This is *physical state management*, not a semantic decision about what facts an agent remembers.

**SGLang.** Zheng et al. [7] provide a programming and serving framework for structured language-model programs. RadixAttention organizes common prompt prefixes and corresponding cached states in a radix tree, allowing multiple requests to reuse exact matching-prefix computation. This is well suited to append-only agent histories, but arbitrary edits can break the shared prefix and require substantial recomputation.

**CacheBlend.** Yao et al. [8] address reuse of cached document chunks in new surrounding contexts. Since token representations depend on preceding text, concatenating independently cached blocks is generally not equivalent to full prefill. CacheBlend selectively recomputes states to recover much of the efficiency benefit while maintaining the evaluated output quality. It provides a useful conceptual comparison for CLM's SCR, although the workloads and approximation strategies differ.

### 3.4 Tools, skills, and agent security

Model Context Protocol (MCP) standardizes interaction with external tools, resources, and prompts; Agent Skills package reusable instructions and supporting assets [12, 13]. These interfaces expand the sources and procedures an agent can encounter, but are not context-management algorithms. AgentDojo [10] provides a benchmark for prompt injection against tool-using agents, reporting 97 realistic tasks and 629 security test cases. Schmotz et al. [11] demonstrate how malicious instructions can be hidden in agent-skill files and referenced scripts. Together, these works motivate a trust model that differentiates an instruction's apparent formatting from its actual authority.

## 4. Context Language Models: Mechanism and Contribution

### 4.1 From append-only history to editable state

The conceptual starting point is the transition rule for the agent's context. A standard append-oriented interaction can be idealized as:

**(1) Standard LM:** `c[t+1] = c[t] ++ f_LM(c[t])`

where `++` denotes concatenation. CLM generalizes the transition:

**(2) CLM:** `c[t+1] = f_CLM(c[t])`

The second operation need not be an append. It can be an insertion, deletion, rewrite, or structural reorganization [1]. In the paper's implementation, the current context is mirrored into a file; the model is given its path and may use general Bash/file operations to edit it. Changes are synchronized to the live context for subsequent inference. If there is no edit, ordinary appending continues. The interface also naturally extends to multiple context files in multi-agent workflows.

This is a change in **context-control semantics**, not inherently a new transformer architecture. Strong zero-shot behavior is demonstrated using existing base models. Additional in-context and parameter-training experiments study whether context policies can improve further.

### 4.2 Diagnostic motivation: ContextBench

The authors introduce four synthetic tasks designed to emphasize context management rather than extensive domain reasoning [1]: Needle Retention (verbatim retention), Sudoku Sketchpad (precise in-place state changes), KV Store (offloading and exact recall), and Log Triage (selective retention and lookup). Context pressure measures total information delivered over an episode relative to a fixed context budget. Their diagnostic varies pressure up to 24 times a 32K-token window.

Importantly, ContextBench gives credit based on information available in the live context, not merely in external files. This makes its interpretation specific: it measures a system's ability to maintain the necessary working state under a particular access and scoring protocol. Strong results are informative but are not a complete test of real-world autonomy, safety, or delayed retrieval.

### 4.3 What makes the policy adaptive?

The observed CLM behaviors include maintaining compact progress ledgers, creating internal note roles, replacing long tool outputs with references, tracking parallel agents, and writing reusable compaction functions [1]. These examples show that the policy can depend on task state rather than a static token threshold. They do not show that every edit is optimal or that omitted information can always be recovered.

The authors also study *textual policy steering* through a skill document. A natural-language directive can alter when to compact, how to segment work, or whether to back up context. A prompt/skill-evolution loop proposes, tests, and selects better guidance. Separately, online reinforcement learning with stepwise group-relative policy optimization trains the model's parameters to improve context behavior.

### 4.4 The efficiency objective and its limitations

Context editing affects computation because serving systems reuse only identical cached prefixes. Let `P_t` be the prompt length at step `t`, `R_t` the longest reusable prefix, `U_t = P_t - R_t` the unmatched suffix, and `G_t` the newly generated tokens. The paper's prefix-reuse FLOPs account for prefill on the unmatched portion plus decoding; for attention layers they also incorporate context-dependent pairwise work [1]. In simplified notation:

**(3) Prefix-reuse FLOPs:** `F_t ≈ F_prefill(U_t; P_t, R_t) + F_decode(G_t; P_t)`

This is substantially more informative than summing logical prompt lengths across calls. Nonetheless, it is not a direct measurement of end-to-end latency, energy, or dollar cost. Tool execution, cache allocation, data transfer, decoding, batching, and utilization are additional cost terms.

The paper also explicitly recognizes the incentive problem: rewarding edit count or removal volume can encourage destructive edits. Its **success-gated efficiency advantage** gives an efficiency reward only among successful trajectories, thereby reducing direct reward for cheap failures [1]. This is an important defense already proposed by the authors; a fair critique must discuss its limitations rather than imply the paper ignores reward hacking.

### 4.5 Suffix Cache Reuse (SCR)

For a context `[A | B | C]` edited to `[A | B' | C]`, exact prefix reuse preserves computation for `A` but normally recomputes `B'` and `C`. SCR attempts to reuse the cached states for surviving `C` while prefilling new material, reducing work after in-the-middle edits. In its SGLang implementation, surviving spans are identified through diffing, relocated, and position-adjusted; the main configuration relocates up to six spans [1]. This reuse is **approximate**, because the surviving states were originally computed in the presence of a different prefix.

This detail is crucial: a token that survives as text does not automatically have a context-invariant hidden state. The paper empirically evaluates the efficiency-quality tradeoff rather than proving exact semantic equivalence. The authors further discuss hybrid architectures containing full-attention and linear-attention layers, where recurrent-state reuse introduces additional design choices [1].

## 5. Evidence: What the CLM Experiments Establish

Table 1 summarizes selected results reported by Shao et al. [1]. These are **paper-reported results** and are not independent reproductions.

| Evaluation | Controlled comparison or setting | Reported outcome | Appropriate interpretation |
|:--|:--|:--|:--|
| BrowseComp-Plus | Qwen3.6-27B, 32K; zero-shot shared backbone | 59.4% accuracy; +11.4% relative to strongest baseline; 21.5% fewer prefix-reuse FLOPs | Better quality-compute tradeoff on evaluated deep-research tasks |
| TerminalBench 2.1 | Same model family; terminal coding | Matched strongest summarization baseline at ~29.5% fewer FLOPs | Efficiency gain without clear accuracy advantage in this comparison |
| TBLite | Coding benchmark | 73.7% versus 67.0% baseline accuracy, at ~91% of baseline FLOPs | Higher reported accuracy with modest inference-compute savings |
| EdgeBench-10 | Qwen3.6-27B; 12-hour repository optimization | Score 44.6 vs. 42.3; 179 vs. 437 prefix-reuse PFLOPs | Long-horizon setting with substantial modeled compute reduction |
| Software World | 24-hour, six-repository agent swarm | 65% greater downstream speedup at matched spend | Promising transfer to jointly optimized downstream packages |
| ContextBench skill evolution | KV Store and other diagnostics | Up to +35.9 percentage points held-out accuracy | Textual context-policy optimization can improve the learned workflow |
| Online RL | Qwen3.5-9B, BrowseComp-Plus | 28.8% to 42.5% accuracy; 1.52 to 1.34 PFLOPs/question | Training improves quality and compute within this setting |
| SCR serving | BrowseComp-Plus, SGLang comparison | Approximately 35% less server-side compute with matched task performance | Approximate cache reuse can yield practical savings in evaluated conditions |

### 5.1 Reading comparisons correctly

An **11.4% relative accuracy gain** is not an 11.4-percentage-point gain. Likewise, the RL result from 28.8% to 42.5% is **+13.7 percentage points**, equivalent to approximately **+47.6% relative**. In the trained-model comparison, the reported 1.34 versus 2.19 PFLOPs per question corresponds to about 38.8% fewer FLOPs than the trained summary-harness comparator; that comparison is different from the pre/post-training CLM cost reduction.

The experimental conditions are not identical everywhere. For example, the paper's headline coding/deep-research comparison figure uses a 32K budget and a 100-turn cap, whereas the detailed TerminalBench 2.1 configuration specifies a 64-turn cap. ContextBench uses GPT-5.4 in the diagnostic setting and Qwen3.6-27B in other settings. Cross-task numbers should therefore not be collapsed into one universal effect size [1].

### 5.2 What remains uncertain

The experiments support the claim that context-file control can outperform several baselines under the reported task, model, budget, and scoring conditions. They do **not** establish universal optimality of model-directed editing, exact correctness of reused cached states, preservation of all latent future-relevant information, immunity to persistent injection, or proportional reductions in cloud deployment cost. These are separate empirical questions.

One particularly useful nuance appears in the SCR analysis: part of its reuse benefit comes from reasoning tokens being stripped from standard chat histories, not just from CLM-generated edits. Accordingly, some benefits of SCR may generalize to non-CLM serving and should not be attributed exclusively to context-editing policy [1].

## 6. Critical Evaluation: Seven Risks, Counterarguments, and Defenses

We distinguish **A = explicitly recognized in the CLM paper**, **I = mechanism-based interpretation**, and **P = our proposed design or test**. An acknowledged risk is not necessarily an experimentally measured failure.

### 6.1 Future-relevant information can be discarded [I, P]

**Concern.** An edit may remove an observation that appears irrelevant at time `t` but becomes necessary at time `t+k`. Because future questions are unknown, local compression quality does not guarantee future usefulness.

**Strong counterargument.** Any bounded context manager must select information; insisting on perfect retention would eliminate the efficiency benefit. The CLM method can retain compact summaries and offload sources, potentially outperforming rigid schedules.

**Our response.** The relevant requirement is not perfect retention in active context, but *recoverability with bounded search cost*. A trusted runtime should retain durable evidence and references to it even when the model removes corresponding active text. Test delayed questions, contradictory updates, rare facts, and task-reversal scenarios. Measure exact recall, retrieval latency, and unrecoverable deletion rate.

### 6.2 Prompt injection may persist inside editable state [A, I, P]

**Concern.** A malicious retrieved webpage or tool result can instruct the model to insert attacker-chosen content into a persistent context note. That note can later acquire apparent authority even after the source disappears.

**Strong counterargument.** Existing summary-based agents already have analogous risks; eliminating context editing does not eliminate prompt injection. The CLM paper explicitly acknowledges this new attack surface.

**Our response.** Differentiate *data persistence* from *instruction authority*. Retaining untrusted evidence is permissible; promoting it to higher-priority instructions or tool privileges is not. Enforce privilege boundaries outside the editable context, preserve provenance for promoted claims, and require authorization for sensitive effects. Evaluate attack success jointly with legitimate-task completion using AgentDojo-style scenarios [10].

### 6.3 SCR trades exactness for efficiency [A, I, P]

**Concern.** Surviving token states are conditioned on the old prefix. Relocating them and adjusting position encodings does not reconstruct all cross-token dependencies under the edited prompt.

**Strong counterargument.** Exact recomputation is not necessarily the best engineering choice if task quality is empirically unchanged and compute savings are substantial. CLM studies the number of relocated spans and observes robust performance over its tested range.

**Our response.** Treat approximation as an explicit runtime policy, not an invisible implementation detail. Compare approximate versus exact prefill on identical edit sequences using output disagreement, logit-level divergence where accessible, verifier pass rate, and edits near safety-critical constraints. Fall back to exact recomputation after high-risk edits or when quality thresholds are violated.

### 6.4 FLOPs are not the whole deployment cost [I, P]

**Concern.** Prefix-reuse FLOPs omit some fixed and dynamic expenses. A policy that reduces FLOPs may add tool round trips, synchronization overhead, or CPU/GPU fragmentation that harms end-to-end latency.

**Strong counterargument.** FLOPs are a useful architecture-sensitive and hardware-independent proxy, and the paper also includes a server-side implementation of SCR.

**Our response.** Report a cost vector rather than a single scalar: task success, FLOPs, time-to-first-token, end-to-end latency, GPU memory and utilization, tokens generated, external tool time, and energy or monetary cost when measurable. Compare complete agent trajectories, not isolated model calls.

### 6.5 Transfer across models and horizons remains open [I, P]

**Concern.** Context policies depend on model ability, task structure, tool reliability, and horizon. An aggressive policy learned on exact-recall diagnostics may generalize poorly to ambiguous, adversarial, or multimodal tasks.

**Strong counterargument.** The paper already evaluates different models, task families, long-running optimization, and both in-context and parameter learning. Its breadth is meaningful.

**Our response.** The fair next step is systematic out-of-distribution evaluation, not declaring the reported breadth insufficient by assertion. Hold policy fixed across model sizes, unseen domains, context lengths, novel tools, and randomized future-question distributions. Measure policy transfer without additional tuning.

### 6.6 Context rewriting complicates reproducibility [I, P]

**Concern.** A final context file is not a complete execution history. Earlier evidence, decisions, and tool outputs may have been removed. For multi-agent systems, edits can also interact with asynchronous tool observations.

**Strong counterargument.** An application may already log every model call and tool action, even if the visible working context is compact. Editable context does not logically preclude auditability.

**Our response.** Make the audit trail a mandatory runtime feature: version each context edit, retain immutable source IDs and hashes, record the policy decision, and support deterministic replay where external nondeterminism is controlled. Evaluate replay fidelity and whether a reviewer can trace consequential claims to original evidence.

### 6.7 Efficiency optimization can produce misleading shortcuts [A, I, P]

**Concern.** Rewarding shorter or cheaper trajectories can encourage early termination, deletion of inconvenient evidence, or task-specific overfitting.

**Strong counterargument.** The authors explicitly anticipate this problem and gate the efficiency advantage on task success, giving no efficiency bonus to unsuccessful trajectories.

**Our response.** Success gating is an important improvement but depends on the completeness of the success metric. A verifier may reward an immediate answer without testing delayed recall or future constraints. Use multi-stage tasks with hidden follow-up queries, retention audits, adversarial task changes, and safety constraints that cannot be traded for compute reductions.

## 7. Proposed Synthesis: A Trusted Context Runtime

We propose a layered architecture in which a model can propose arbitrary *working-context* revisions, but a trusted runtime controls commit, authority, provenance, recovery, and inference-cache correctness. This is a design hypothesis, not an implemented or experimentally validated system.

### 7.1 Separation of responsibilities

**Layer A — Model and context policy.** The model decides what is relevant, prepares summaries, maintains a compact plan, requests retrieval, proposes context edits, and may learn those policies through instructions or RL. The model does not grant itself new tool privileges.

**Layer B — Context runtime.** A context manager validates structured edits, checks token budgets, versions accepted state, maintains provenance links, exposes rollback/retrieval, and chooses whether cached inference state can be reused. Its durable event log cannot be deleted through context-edit actions.

**Layer C — Trusted outer system.** The execution environment owns the actual instruction hierarchy, tool permissions, secrets, external network rights, and side-effect approvals. Decisions with real-world consequences pass through this boundary even if the model's notes recommend them.

A compact representation is:

`External sources -> Admission + provenance -> Versioned working context <-> Model policy`

`                                  |                     |`

`                                  v                     v`

`                         Immutable evidence log   Serving runtime / KV cache`

`                                  |                     |`

`                                  +---- Trusted authorization broker ----> Tools / actions`

### 7.2 A concrete context object

The active context could be modeled as a versioned set of typed entries:

`Entry = {id, text_or_ref, source, trust_label, timestamp, retention_class, version, dependencies}`.

Types might include `instruction_reference`, `user_constraint`, `task_plan`, `tool_observation`, `verified_fact`, `hypothesis`, `derived_summary`, and `retrieval_pointer`. The type and trust label are assigned or checked by the runtime; they are not promoted to higher authority simply because a model writes a heading such as “SYSTEM”. A derived summary carries references to the observations from which it was constructed.

A proposed edit produces a new working snapshot, `C_(t+1) = Commit(C_t, proposal_t, policy)`, if it passes validation. The full event history `H_t` remains append-only. Thus `C_t` can be small while `H_t` remains recoverable.

### 7.3 Practical controls

1. **Pinned constraints and recoverable evidence.** Keep critical user requirements in a runtime-protected record; permit compact references in active context. Differentiate “not currently visible” from “irretrievably destroyed.”
2. **Trust-preserving transformations.** Summarization can compress content but cannot turn an untrusted web instruction into a system instruction. Provenance metadata survives edits.
3. **Capability-scoped actions.** Tools are invoked through an external authorization broker; working notes do not create permissions.
4. **Transactional edits.** Apply edits atomically with version checks. Conflicts trigger reconciliation instead of silently overwriting another agent's work.
5. **Cache-aware inference.** Use exact prefix reuse where valid, approximate suffix reuse under explicit policy, and selective full recomputation when risk is elevated.
6. **Observability.** Log context diffs, tool evidence, policy decisions, cache mode, outcome, and cost. Support replay and post-hoc attribution.

### 7.4 Why not simply prohibit arbitrary edits?

Confining the model to fixed operations would sacrifice part of CLM's adaptive advantage. The proposed boundary is therefore narrower: allow flexible edits to *working state* while making authorization and evidence integrity non-editable. This preserves the research direction's main insight while moving safety-critical invariants out of natural-language policy.

A possible tradeoff is added runtime complexity and logging overhead. The architecture should be rejected or simplified if it fails to improve a measured reliability-efficiency frontier relative to a well-engineered CLM baseline.

## 8. Evaluation Plan: Falsifiable Questions Rather Than Promised Gains

### 8.1 Research questions and hypotheses

**RQ1 — Retention:** Does recoverable history reduce failures on delayed, future-relevant facts compared with ordinary editable context? **H1:** Recovery lowers irreversible information loss at the expense of storage and occasional retrieval latency.

**RQ2 — Security:** Can provenance-enforced trust boundaries reduce persistent prompt-injection success without unacceptable loss of legitimate-task completion? **H2:** Authorization and trust controls improve joint security-utility, but their effect depends on attack surface and policy design.

**RQ3 — Serving correctness:** Which edit characteristics predict when approximate SCR diverges from exact recomputation? **H3:** Earlier, larger, and semantically sensitive edits increase the value of exact recomputation; this is an empirical hypothesis rather than a proven monotonic law.

**RQ4 — End-to-end efficiency:** Do lower prefix-reuse FLOPs imply lower real-world workload cost? **H4:** The relationship is positive in many cases but varies with tool latency, batching, and cache behavior.

**RQ5 — Transfer:** Does a policy trained on one model or workload retain its quality-cost advantage under distribution shift? **H5:** Transfer will be uneven, motivating runtime constraints independent of model competence.

### 8.2 Comparison systems and ablations

Use a shared base model, context budget, tool environment, and time/turn limits wherever possible. At minimum compare: (A) append-only with bounded context; (B) fixed-threshold summarization; (C) an external-memory policy; (D) unmodified CLM-style editable context; (E) CLM plus provenance and durable recovery; (F) E plus authorization guards; and (G) F plus cache-aware exact/approximate serving. The experiment must state any deviations from reproduced paper implementations.

Ablate components individually: version log on/off; recoverable pointers on/off; provenance enforcement on/off; cache recomputation policy; immutable constraints; model-selected versus rule-selected compaction; and training with versus without success-conditioned efficiency rewards. Component-level comparisons are necessary to establish whether gains come from added control, extra information, or simply more computation.

### 8.3 Test workloads

**ContextBench-like diagnostics:** Needle Retention, Sudoku, KV Store, and Log Triage, with the original scoring limitations reported explicitly. Add delayed retrieval and task reversal tests as *new benchmarks*, not modifications mislabeled as original ContextBench results.

**Long-horizon coding and research:** TerminalBench-style verifier-scored tasks, browsing/research tasks with source-grounded answers, and repository optimization. Track incorrect answers and the source of their errors.

**Adversarial workflows:** Tool-output and skill-file injection, attempted privilege escalation through “promoted” notes, malicious source references, and cross-agent contamination. Evaluate both attacker success and legitimate task success.

**Serving microbenchmarks:** Controlled edits varying position, length, number of surviving spans, and semantic importance. Compare exact-prefill, normal prefix cache, SCR, and guarded fallback.

### 8.4 Metrics and methodology

Primary metrics: verifier-scored task success; exact retention and recovery accuracy; attack success rate; permitted-task completion; inference FLOPs; end-to-end time; time-to-first-token; memory usage; and tool overhead. Secondary metrics: replay completeness, provenance coverage, unnecessary edits, rollback frequency, and human-auditable explanation fidelity.

Use identical task seeds and paired comparisons, repeated trials for stochastic agents, reported confidence intervals, and predefined exclusion rules. When statistically feasible, bootstrap paired success-rate differences; distinguish relative percentages from percentage points. Report outcome distributions, not just best-of-run scores. For long-running optimization, specify whether curves show mean, median, final, or best-of-seed performance.

### 8.5 Falsification and failure conditions

The proposal should be considered unsuccessful if recoverability does not meaningfully improve delayed correctness; if security controls merely block legitimate tools; if replay cannot reconstruct consequential decisions; or if total latency/memory overhead overwhelms benefits under a predefined cost budget. A hybrid runtime that is more complicated but never improves the Pareto frontier over simpler baselines would not justify deployment.

## 9. Discussion: The OS Analogy, Properly Bounded

The most useful systems analogy is that the context window functions as a limited working set, external stores provide slower backing information, and the serving cache contains a computational representation that can be reused subject to validity rules. However, unlike traditional memory pages, natural-language observations have uncertain semantic importance, multiple possible interpretations, and fluctuating future relevance. “Eviction” may require lossy abstraction rather than a reversible byte-for-byte relocation; retrieval is itself a probabilistic information-finding operation.

This suggests an architectural principle: **delegate semantic prioritization to the model, but delegate integrity, authority, and accounting to trusted machinery.** A model can learn which facts or summaries are useful; it should not be able to rewrite the fact that a source was untrusted, silently erase forensic records, or treat a cached representation as exact without a policy that says approximation is acceptable.

The three dimensions of context—what information exists, how it is managed, and where authority is enforced—also provide a way to reconcile apparently competing research lines. RAG, RLMs, memory hierarchies, CLM, and KV-serving systems may form different layers of one agent architecture rather than competing end-to-end products.

## 10. Conclusion

CLM makes a strong case that context management can become a learned, model-directed capability rather than a fixed application-side heuristic. Its evidence spans diagnostics, coding, deep research, longer-horizon repository optimization, contextual skill evolution, reinforcement learning, and practical cache-reuse mechanisms. Yet the paper's own design introduces nontrivial systems questions: the model can remove future-relevant information, preserve untrusted text, and create context edits whose cached computational states are only approximately reusable. In addition, reductions in modeled FLOPs do not automatically establish equivalent reductions in total deployment cost.

Our proposed synthesis is a trusted context runtime that preserves CLM's flexible working-state policy while requiring recoverability, provenance, authorization, versioning, and explicit cache-validity decisions. This is not presented as a demonstrated improvement. It is a falsifiable research direction with a concrete comparison plan and failure criteria. The broader thesis is that **agentic ML systems scale not only computation but also the selection, transformation, execution, and governance of information over time**. Context should therefore be treated as a first-class systems resource.

## References

[1] Shao, R., Shen, S. Z., Yin, J. O., et al. (2026). *Context Language Models*. arXiv:2609.37725. https://arxiv.org/html/2609.37725

[2] Lewis, P., Perez, E., Piktus, A., et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. arXiv:2005.11401. https://arxiv.org/abs/2005.11401

[3] Packer, C., Wooders, S., Lin, K., et al. (2023). *MemGPT: Towards LLMs as Operating Systems*. arXiv:2310.08560. https://arxiv.org/abs/2310.08560

[4] Zhang, A. L., Kraska, T., & Khattab, O. (2025). *Recursive Language Models*. arXiv:2512.24601. https://arxiv.org/abs/2512.24601

[5] Liu, N. F., Lin, K., Hewitt, J., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. Transactions of the Association for Computational Linguistics, 12, 157–173. https://aclanthology.org/2024.tacl-1.9/

[6] Kwon, W., Li, Z., Zhuang, S., et al. (2023). *Efficient Memory Management for Large Language Model Serving with PagedAttention*. Proceedings of SOSP 2023. https://arxiv.org/abs/2309.06180

[7] Zheng, L., Yin, L., Xie, Z., et al. (2024). *SGLang: Efficient Execution of Structured Language Model Programs*. NeurIPS 2024. https://proceedings.neurips.cc/paper_files/paper/2024/hash/724be4472168f31ba1c9ac630f15dec8-Abstract-Conference.html

[8] Yao, J., Li, H., Liu, Y., et al. (2025). *CacheBlend: Fast Large Language Model Serving for RAG with Cached Knowledge Fusion*. EuroSys 2025. https://www.microsoft.com/en-us/research/publication/you-only-prefill-once-combining-cached-knowledge-for-large-language-model-serving-with-cacheblend/

[9] Kang, J., Ji, M., Zhao, Z., & Bai, T. (2025). *Memory OS of AI Agent*. EMNLP 2025, 25961–25970. https://aclanthology.org/2025.emnlp-main.1318/

[10] Debenedetti, E., Zhang, J., Balunović, M., et al. (2024). *AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents*. NeurIPS 2024 Datasets and Benchmarks. https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html

[11] Schmotz, D., Abdelnabi, S., & Andriushchenko, M. (2025). *Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections*. arXiv:2510.26328. https://arxiv.org/abs/2510.26328

[12] Model Context Protocol. (2026). *Official documentation and specification*. https://modelcontextprotocol.io/

[13] Agent Skills. (2026). *Open specification and documentation*. https://agentskills.io/

---

**Evidence note.** All named benchmark values above are attributed to the cited sources. The layered runtime, risk mitigations, research questions, hypotheses, and evaluation protocol are proposed synthesis. No custom implementation, original benchmark run, or measured improvement is asserted in this report.
