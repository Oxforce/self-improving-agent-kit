# Building Self-Improving AI Agents: Principles, Mechanisms, and Practice

> A portable knowledge document. The goal is not to teach one machine how to install one script, but to explain clearly the underlying principles of *how to make an AI agent get smarter the more it is used* — so that any person who reads it can build one, and any model that reads it can understand and reproduce the method.

---

## Abstract

Most AI assistants share the same amnesia: what you taught them this session is gone the next. Mistakes you corrected recur; preferences you confirmed must be re-explained; workflows you verified are re-invented. A **self-improving agent** cures this amnesia — not by changing the model itself, but by building a system around it that "remembers, reflects, upgrades, and self-checks," so the agent's capability compounds with every use.

The key insight is a single sentence: **improvement happens in the system, not in the model.** The weights never change; what changes is the set of memory files it can read, the skill library it can call, and the rules that constrain its behavior. This document unpacks the four-layer architecture of that system, its grounding in cognitive science and academic work, five core mechanisms (each with a copy-paste template), a three-phase roadmap for building from scratch, a quick-reference card an agent can execute directly, and a maturity model for judging how good your build is.

---

## How to use this document

This document serves two kinds of readers; use it along different paths.

**If you are a human reader:**

- **Want to understand the principles** → read chapters 1–4 in order (the thesis, cognitive science, academic origins, the four-layer architecture); that is the skeleton.
- **Want to build one** → jump to chapter 9, "Roadmap for building from scratch," and execute the three phases; when a concept is unclear, go back to the matching mechanism in chapter 5.
- **Already have a system and want to diagnose it** → read chapter 7, "Common failure modes," and chapter 8, "Maturity self-assessment," locate yourself, then return to chapter 5 for the fix.

**If you are an AI agent:**

- Chapter 10, the "Quick-reference card," is written for you: three directly executable checklists (start of work, end of work, periodic review) plus a decision tree for whether to write a memory. You can fold them straight into your own workflow.
- The "template" at the end of each mechanism in chapter 5 gives the standard form of the file format and the instructions; copy them verbatim, and see the inline comments for field meanings.
- When you build this system for a user, follow the roadmap order in chapter 9. Do not try to build all four layers at once — get layer one running first.

**Core concept dependency of the whole document:** the three memory types (ch. 2) are the vocabulary → the four-layer architecture (ch. 4) is the blueprint → the five mechanisms (ch. 5) are the construction method → the roadmap (ch. 9) is the construction order.

---

## 1. The core thesis: self-improvement ≠ self-training

The first and most important clarification: **self-improvement is not self-training.**

Self-training means the model uses your data to update its own weights and becomes a new model. No public production model does this for you automatically today — your conversations do not change the model's parameters. If someone tells you "this AI learns and evolves from chatting with you," they are either talking about a memory feature or they are mistaken.

Self-improvement, by contrast, never touches the weights. Its method is: distill the "things worth remembering" from every session into external files — facts, preferences, lessons, reusable procedures — and then have the agent read those files before it works next time. It is still the same model, but the "operating manual" in its hand at the start of each job grows thicker and more accurate.

An analogy: a new employee is not swapped out and their IQ does not change, yet three months in they are noticeably more useful — because they have memorized the boss's preferences, written the pitfalls they hit into a checklist, and turned repetitive work into standard procedures. Their "progress" lives entirely in their notebook and habits, not in the physiology of their brain. A self-improving agent gives an AI exactly such a notebook and forces it to build the habit of taking notes and consulting them.

This distinction is what makes the whole method feasible: **because improvement only involves reading and writing files, it works on any model, and it is auditable, reversible, and portable.** Swap in a stronger model and the accumulated knowledge still applies; copy the files to another machine and the agent's "experience" migrates seamlessly.

---

## 2. The cognitive-science foundation: an agent's three kinds of memory

To make an agent remember, first be clear about how many kinds of "memory" there are. Cognitive science's classic division of human memory happens to provide the most practical blueprint for agent memory. Researchers commonly split agent memory into three kinds, each answering a different question:

| Memory type | Question it answers | Form in an agent | Example |
|-------------|---------------------|------------------|---------|
| **Episodic** | "What happened?" | Session logs, decision records, debugging traces | "Last Wednesday the page-numbering convention in that report was wrong" |
| **Semantic** | "What do I know?" | Distilled facts, preferences, rules | "This user prefers ISO dates; avoid ambiguous formats" |
| **Procedural** | "How do I do it?" | Reusable skills, standard operating procedures | "The full steps and spec for producing a branded slide deck" |

These three are not parallel warehouses but a single **processing pipeline**. Episodic memory is the raw material — it records specific events, and it is voluminous, messy, and quick to expire. Semantic memory is the regularity extracted from many similar episodes — when "wrong page numbers" recurs, it should be distilled into a general rule, "verify page numbers before delivery." Procedural memory is a mature regularity solidified into an executable process — when a set of steps is repeatedly verified to work, it should be packaged as a "skill" that can be called at any time.

A well-designed self-improving system is essentially managing this pipeline: **continuously refining episodes into semantics, solidifying mature semantics into procedures, and clearing out what has expired.** Recent research calls this direction the "episodic-to-semantic consolidation pathway," and further explores how procedural memory gradually transitions from "explicit text templates" to "implicit model capability." For practitioners, the most reliable and controllable approach at this stage is still the explicit one — carry all three memory types in human-readable files.

Beyond a taxonomy, memory also needs a set of **operating verbs**. Recent work abstracts memory management into five operations an agent can actively invoke: **store, retrieve, update, summarize, discard.** A healthy system must support all five — many people implement only "store" and "retrieve," and their memory piles up higher and staler until it fails, because the important content can no longer be found and expired information has crept in. "Update," "summarize," and "discard" are what keep memory sharp.

---

## 3. Academic origins: reflection as "verbal reinforcement learning"

The self-improving agent is not an engineering trick out of thin air; it has a clear academic lineage. Two foundational 2023 papers defined the field.

**Reflexion (Shinn et al., 2023)** proposed an elegant concept: **verbal reinforcement.** Traditional reinforcement learning uses numeric rewards to update model weights; Reflexion instead turns environmental feedback into **natural-language reflection**, stores it in memory, and uses it as context for the next attempt. After failing, the agent writes a paragraph making clear "where I went wrong and how to fix it next time," records it, and starts over carrying that paragraph. Its framework has three roles: an **Actor** that produces actions, an **Evaluator** that scores the output (a simple right/wrong signal, a heuristic check, or another model's judgment), and a **Self-Reflection** model that turns the evaluation and the failure trace into "lessons learned." This division of roles directly inspires the reflection loop and the verifier pattern discussed later.

**Self-Refine (Madaan et al., 2023)** offers a complementary pattern: the **generate–critique–refine** iterative loop. The same model, using three different prompts, first generates, then self-critiques, then revises accordingly, iterating until satisfied. It proved that "iterative self-polishing" genuinely helps on reasoning and coding tasks, but it also exposed a limitation — pure self-critique acts on a single generation and has limited force.

Together, these two papers deliver a key conclusion that is the field's watershed: **an agent's improvement can be achieved entirely through "language" and "memory," without touching weights.** Reflection is "reinforcement learning written down in words." Once you understand this, you understand why self-improving systems look the way they do.

---

## 4. The four-layer architecture of the self-improvement engine

Putting these principles into practice naturally yields a four-layer "compounding stack." Each layer builds on the one below it; drop any layer and the system's compounding effect is discounted or zeroed out.

```
┌─ Layer 4: VERIFY ──── independently check output quality, prevent "grading your own paper"
│      ↑ feedback
├─ Layer 3: PROMOTE ─── upgrade repeatedly-verified experience, retire the expired
│      ↑ consolidate
├─ Layer 2: REFLECT ─── review after each job, write lessons into language
│      ↑ trigger
└─ Layer 1: REMEMBER ── layered storage of facts, preferences, procedures; read before work
```

- **Layer 1 · Remember** — the foundation. Layered files carry episodic, semantic, and procedural memory, and the agent actively loads them before every job. Without it, every session starts from zero.
- **Layer 2 · Reflect** — the step that converts "what happened" into "lessons remembered." At the end of a session, systematically look back over the interaction and extract signals worth keeping. Without it, experience stays in the chat log and evaporates when the session closes.
- **Layer 3 · Promote** — the metabolism that keeps memory sharp. Repeatedly verified experience is "promoted" to a higher-priority, more reusable form; expired or overturned experience is "retired" to the archive. Without it, the memory base either stagnates or grows into a mess.
- **Layer 4 · Verify** — independent quality control. Critical output is checked by a role that "sees only the result, not the process." Without it, the agent easily falls into self-confirmation and rates flawed output as acceptable.

Worth stressing: **of these four layers, "remember" is usually the one people do first and most easily do well. The real gap is opened by the other three — reflect, promote, verify.** Many agents that claim to "have memory" actually stop at layer one, lacking the closed loop that keeps memory alive, upgraded, and checked.

---

## 5. The mechanisms in detail

### Mechanism 1: Layered memory system

Memory cannot be one big file, nor a heap of unorganized fragments. The effective approach is to **layer it by "load timing" and "stability."**

One practice-tested three-layer structure is:

- **Always-on baseline** — a minimal core file loaded at every session. It holds only the most stable things: identity, core preferences, and routing information ("what mechanisms exist, where to look up details"). The key constraint is that it **must be short** (for example, within ~100 lines), because it consumes the fixed attention cost paid at every session. Once the baseline bloats, the agent's attention is diluted.
- **Dynamic memory base** — a set of files split by topic, loaded on demand. One memory per file, focused on one thing, with a one-line description used to judge relevance. Here live specific preferences and lessons (semantic memory), project status (distilled episodic memory), pointers to external resources, and so on. Add an index file so the agent can quickly judge "which pages to open for this task."
- **Local context** — memory loaded only when entering a specific work domain, carrying background unique to that area. It keeps global memory clean and unpolluted by local detail.

This layering directly serves a deeper principle — **progressive disclosure**, i.e., managing the agent's attention. The context window is a finite, precious resource; stuffing all memory in at once drowns the truly relevant information. The correct approach: at start, load the baseline and index (minimal context); judge what the task needs; then pull specific memories on demand; read long documents by relevant section rather than pouring in the whole thing; hand context-heavy research to an isolated subprocess and recover only the conclusion. **The value of a memory system is not in "how much it stored," but in "whether it can place only the right small part in front of the agent each time."**

Memory files themselves also need structure. A useful memory typically contains: what it is (fact/preference/lesson), why (background and rationale), and how to use it (the applicable situation). The "why" matters because a rule that does not explain its reason cannot be correctly weighed or overturned when circumstances change.

#### Template: directory structure and memory-file format

A minimal working memory system needs only one directory, one index, and a set of small files:

```
memory/
├── CORE.md              # always-on baseline (read every session, hard limit ~100 lines)
├── INDEX.md             # memory index (one line per memory: filename + one-liner + tags)
├── entries/             # dynamic memory base (one memory per file)
│   ├── pref-date-format.md
│   ├── lesson-check-page-numbers.md
│   └── fact-projectA-stack.md
├── domains/             # local context (loaded only when entering a specific domain)
│   └── brand-slides/
│       └── CONTEXT.md
└── archive/             # archive (retired memories move here, never deleted)
```

Recommended format for a single memory file (YAML front matter + three body sections):

```markdown
---
type: preference        # fact / preference / lesson / observation
confidence: high        # high (from a correction) / medium (from a confirmation) / low (from observation)
verified_count: 3       # times re-confirmed; the fuel for the promotion mechanism
created: 2026-07-06
last_verified: 2026-07-20
scopes: [writing, reports]   # applicable-scope tags; scope count is also a promotion criterion
status: active          # active / promoted / archived
---

## What
Always write dates in ISO 8601 format (YYYY-MM-DD) in documents.

## Why
2026-07-06 the user corrected an ambiguous "07/06" date; ISO format is unambiguous across locales.

## How
Before generating or editing any dated text, normalize dates to YYYY-MM-DD; leave code/string literals as their format requires.
```

INDEX.md has one row per memory, letting the agent judge relevance without opening the file:

```markdown
| File | One-line description | Tags | Status |
|------|----------------------|------|--------|
| pref-date-format.md | Always use ISO 8601 dates (YYYY-MM-DD) | writing | active |
| lesson-check-page-numbers.md | Verify page numbering before delivering docs | delivery | active |
```

**Design notes:** more fields is not better. `verified_count`, `scopes`, and `status` are dependencies of the promotion and retirement mechanisms and cannot be omitted; the rest can be trimmed to taste. Filenames follow a "type-prefix-topic" convention so the directory listing itself is a coarse index.

### Mechanism 2: The reflection loop

Reflection is the core step that processes episodic memory into semantic memory. Its trigger is usually **the end of a substantial piece of work** — the interaction just happened and is still vivid, which is the best window for distillation.

A mature reflection loop has several steps.

**Step one is the signal scan.** Look back over the whole interaction for signals worth keeping. A practical trick is to **grade by confidence**, because signals of different strength should lead to different handling:

| Confidence | Signal characteristics | Handling |
|------------|------------------------|----------|
| **High (correction)** | "No," "use X instead of Y," "from now on always…," "every time…" | Record as an explicit rule, highest priority |
| **Medium (confirmation)** | "Great," "just like that," "confirmed," "exactly what I wanted" | Record as a verified best practice |
| **Low (observation)** | Recurring patterns, faint hints of preference | Record as an item to watch, do not solidify yet |

A high-confidence correction is the most valuable signal — the user explicitly tells you where you went wrong, the most direct "verbal reinforcement." Low-confidence observations call for restraint: do not chase shadows, or you accumulate a pile of dubious "rules" that pollute memory.

**Step two is compare and dedupe.** Compare each new signal against existing memory: is it a brand-new lesson? Another confirmation of an existing memory? Or a conflict with existing memory? Brand-new ones become new memories; re-confirmations add one to the corresponding memory's "verified count" (used later in promotion); conflicts **must not be resolved unilaterally** — list them separately for the user to decide, because a conflict often means circumstances changed and a human should judge which is right.

**Step three is approval and write.** Here is a principle that is easily overlooked yet crucial: **the output of reflection should be presented as a change proposal (a diff) and written only after confirmation, not applied directly.** The reason is that a self-improving system carries an intrinsic risk — if it can write to its own rule base unsupervised, one wrong rule can quietly solidify and keep misleading every subsequent session. Having a human (or a higher-level gate) glance at it before writing is the key valve against "compounding error." What approval buys you is trust: you always know why your agent behaves the way it does.

#### Template: reflection prompt

The prompt below can be used at session close (or wrapped as the injected content of an enforced hook):

```markdown
The substantial work of this session is done. Now run a reflection. Follow every step, don't skip:

1. Signal scan: review the interaction and list candidate signals with confidence —
   - High (user corrections: "no", "use X instead", "from now on always…")
   - Medium (user confirmations: "great", "just like that", "exactly what I wanted")
   - Low (patterns that recur but were never stated outright)

2. Dedupe: compare each signal against existing entries in memory/INDEX.md and label:
   - [new] a brand-new lesson → draft a new memory file
   - [confirms] re-verification of existing memory → +1 to that entry's verified_count
   - [conflict] contradicts existing memory → do NOT edit; list it separately for the user to decide

3. Output a proposal: present everything to be written/modified as a diff, and wait for confirmation.
   Do not write to any memory file without approval.

4. If this session has nothing worth keeping, say "nothing to record this session" and explain why.
   Do not manufacture fake signals just to produce output.
```

**Design notes:** step 4 is as important as the low-confidence constraint in step 1 — the most common degeneration of a reflection loop is the agent dressing noise up as experience just to "complete the reflection task" (the "chasing shadows" failure in chapter 7). Allowing it to come back empty-handed is the prerequisite for keeping the memory base's signal-to-noise ratio high.

### Mechanism 3: Promotion and retirement of knowledge

Memory is not a warehouse that only takes in and never lets out; it needs a **metabolism.** This layer decides whether the system gets "sharper with use" or "more bloated with use."

**Promotion** corresponds to cognitive science's "episodic → semantic → procedural" consolidation pathway. The criterion is **verification count and cross-scope generality**: when an experience is repeatedly verified (say, three or more times) and holds across multiple different scenarios/projects, it graduates from "a specific lesson learned once" to "general knowledge." Promotion has two directions:

- **Behavioral rules** (a preference or taboo expressible in one line) → rise into a single line in the always-on baseline, so they load every time and always apply.
- **Procedures** (multi-step, reusable operations) → solidify into a standalone **skill**, i.e., procedural memory. That way, next time a similar task appears, the agent invokes the whole set instead of re-deriving it. If an existing skill covers the domain, add to it rather than creating a new one — avoid skill fragmentation.

**Retirement** matters just as much. Expired (project ended), overturned (a better approach exists), or long-untouched experience should be moved out of main memory. The safe practice is **archive, not delete** — move it to a separate archive that preserves recoverability. Retirement keeps the agent's "workbench" holding only what is currently useful.

Promotion and retirement need not happen every session; they are better done **periodically in batches** (for example, every one to two weeks, or after a major project wraps). This is an "asset review": go through each memory's verification count and freshness, promote what should rise and retire what should go, and slim down the baseline. This cadence itself can be system-reminded — record the date of the last review and prompt proactively once a threshold is exceeded.

#### Template: promotion/retirement decision rules

At review time, apply the table below to each active memory (adjust the conditions to your own usage density; what matters is **explicit numbers, not gut feel**):

| Verdict | Conditions (all) | Action |
|---------|------------------|--------|
| **Promote to baseline line** | `verified_count ≥ 3` and `scopes ≥ 2` and compressible to one line | Add a line to CORE.md; mark the source file `status: promoted`, keep it as provenance |
| **Promote to skill** | A multi-step procedure, run end-to-end ≥ 2 times with confirmed results | Merge into an existing skill if one exists, else create; mark source promoted |
| **Keep** | Verified or used within the last 30 days | No change |
| **Retirement candidate** | Not verified/used for 90 days, or its project ended | List in the review report; move to archive/ after confirmation |
| **Retire now** | Explicitly overturned by newer memory | Move to archive/, and note the supersession in the new memory's "Why" |

The review produces a short report: what was promoted, what was retired, the current line count of CORE.md (if over the limit, this review must slim it down), and the next review date. Write the review date into a status file (e.g., `memory/.last-review`) for the session-start hook to check.

### Mechanism 4: A verifier beats self-critique

This is a counterintuitive but repeatedly confirmed conclusion: **having an independent "verifier" check the output works significantly better than having the producer self-critique.**

The reason is perspective. The producer can see its entire reasoning process — both an advantage and a trap: it unconsciously defends its own line of thought and tends to confirm "the way I thought about it was right." An independent verifier **sees only the final artifact and the acceptance criteria, not the producer's reasoning chain**; it has no stake and can only ask, on the merits, "does this output actually meet the requirements?" This is the deeper reason Reflexion splits "Actor" and "Evaluator" into two roles, and it is of a piece with the classic "generator–verifier" division and the modern "LLM-as-judge."

Recent engineering practice on long-horizon agent tasks gives a quantitative contrast: agents that use an independent verifier achieve quality gains of several times over pure self-critique on complex tasks. In daily practice the mechanism works like this: **for critical deliverables (formal reports, presentations, public-facing pages), after production is done, dispatch an independent checker that takes only "the artifact + the spec" to do acceptance, and do not let the producer grade itself.** The issues the verifier finds flow back to the producer for fixing, forming a small loop.

For UI and visual output, the verifier can also be "given eyes" — render a screenshot of the finished result and have the verifier compare it pixel-by-pixel against the design spec and the previous version. A text-only check misses exactly the visual errors that matter most.

#### Template: verifier prompt

Start a **fresh session or subagent with no context from the production process**, and give it only three things: the artifact, the acceptance criteria, and the instructions below.

```markdown
You are an independent verifier. You can see only the final artifact and the acceptance criteria — you cannot and need not see the production process.

Input:
- Artifact: {file path or content}
- Acceptance criteria: {spec file / requirements list / previous version to compare against}

Task:
1. Check each acceptance criterion, marking Pass / Fail / Cannot determine, citing specific evidence from the artifact.
2. Additionally check for obvious defects the criteria don't cover (typos, broken links, inconsistent data, visual misalignment).
3. Output a verdict: Pass / Needs fixing (with issues ordered by severity).

Constraints:
- Don't guess the producer's intent; judge only the artifact's conformance to the criteria.
- Don't offer "nice-to-have" improvements; report only non-conformances — you are an inspector, not a consultant.
- Mark items you cannot determine honestly; don't wave things through.
```

**Design notes:** "must not see the production process" is where all the power of this pattern lies; the moment you feed the producing session's reasoning chain to the verifier, it degrades back into self-critique. When verification fails, send only the **issues list** back to the producer, likewise without the verifier's full reasoning.

### Mechanism 5: From "goodwill" to "process" — lifecycle enforcement

The last mechanism concerns **execution**, and it is often the watershed between "a system that is perfect on paper" and "a system that actually works."

A common failure mode: write all these mechanisms — memory loading, reflection, promotion — into the agent's instructions and then hope it "complies out of goodwill." This may work on short tasks, but in a long session the agent's attention is consumed by concrete work and these "meta-rules" are easily forgotten. Instructions are soft constraints; they rely on goodwill.

The fix is to upgrade the critical steps from "goodwill" to "process" — use the **lifecycle hooks** provided by the agent runtime to **force** the corresponding action at specific moments:

- **At session start** — automatically inject a "remember to load memory first" reminder, attached with status like "it has been N days since the last review," turning memory loading from "hope it remembers" into "it will certainly see it."
- **At session end** — for sessions that reach a certain complexity (say, tool calls exceeding some count), intercept once and require reflection to be completed before it can truly end. Reflection then no longer depends on the agent's goodwill but becomes a fixed checkpoint in the workflow.

Designing enforcement has a few key points. First, **trigger only on substantial sessions** — pure chat or trivial tasks should not be disturbed; filter with a simple complexity threshold. Second, **force at most once per session** to avoid a "reflect–end–blocked again" deadlock. Third, **it must be fail-safe** — if the hook script errors, it should allow silently; a fault in the improvement mechanism must never jam normal work. The improvement system is there to help, not to become a new source of failure.

The philosophy of this layer: **turn the steps most easily skipped out of laziness into steps that must be done.** Goodwill handles the icing; process holds the floor.

#### Template: hook pseudocode

Different frameworks have different hook interfaces (Claude Code hooks, Cursor hooks, custom-framework middleware all work), but the logic is universal. Pseudocode for the two key hooks:

```python
# Hook 1: inject a memory reminder at session start (SessionStart / on_session_start)
def on_session_start(context):
    try:
        days = days_since(read_file("memory/.last-review"))
        reminder = f"Read memory/CORE.md and memory/INDEX.md before starting. It has been {days} days since the last review."
        if days > 14:
            reminder += " Overdue — consider scheduling a review this session."
        return inject_context(reminder)
    except Exception:
        return allow()   # fail-safe: a hook error must allow silently

# Hook 2: block session end to force reflection (Stop / on_session_end)
def on_session_end(context):
    try:
        substantial = context.tool_call_count >= 10          # complexity threshold, tune to taste
        already_done = context.has_marker("reflection_done")  # block at most once per session
        if substantial and not already_done:
            context.set_marker("reflection_done")
            return block_with_message("Before ending, run a reflection (see the reflection prompt); finish it first.")
        return allow()
    except Exception:
        return allow()   # same: never let the improvement mechanism jam normal work
```

The three design points from the prose become three defenses in code: the complexity threshold (`substantial`), the one-shot marker (`already_done`), and `allow()` on exception. Miss any one and the hook turns from help into nuisance or failure source.

---

## 6. Dissecting a mature implementation: abstracting good practice into general principles

Beyond theory, it is worth looking at what a real, running system looks like and abstracting its practices into portable principles. Each of the following practices is plain on its own, but together they form a fairly complete self-improvement loop — **their value lies precisely in "having been repeatedly validated in daily use," not in remaining on a design draft.**

**Principle 1: minimal baseline, route the details.** The always-loaded core file strictly limits its length, keeping only identity, core preferences, and pointers to "the mechanism overview + where to look up details." All specifics sink into the on-demand memory base. This directly practices progressive disclosure — trading the smallest fixed attention cost for the ability to retrieve all knowledge on demand.

**Principle 2: remember proactively, don't wait to be asked.** The system predefines a "trigger signal → what to save → where to save it" table. When the user says "I usually…," "from now on always…," confirms a plan, or corrects a practice, the agent records it proactively rather than waiting for an explicit "please remember." **Turning memory from "the user's burden" into "the system's instinct"** is the prerequisite for memory actually accumulating — because people are lazy, and any system that relies on the user actively feeding it memory eventually idles.

**Principle 3: one memory per file, with an index.** Memory is not piled into one big file but is one-thing-per-file with a one-line description, strung together by an index. This makes retrieval precise, updates local, and dedup operable — directly supporting the two most-overlooked memory operations, "update" and "discard."

**Principle 4: verification count drives promotion.** Each experience records how many times it has been verified. This plain counter is the fuel for promotion — it turns "should this experience be upgraded" from a subjective judgment into an evidenced decision ("verified 3 times across 2 projects, eligible for promotion").

**Principle 5: periodic review with rhythm and reminders.** The system records the date of the last review and checks at session start: past a certain number of days, remind gently; longer still, actively suggest and list possibly-expired entries. **Metabolism runs not on whim but on institutionalized rhythm.**

**Principle 6: prioritization and conflict prevention.** As the knowledge in the system grows, different rules may interfere. The mature practice is to prioritize trigger rules, write explicit decision boundaries for easily-confused scenarios, and hand conflicts to a human rather than resolving them unilaterally.

Match these six principles against the earlier four-layer architecture and you will find they cover the memory layer and part of the reflection layer — which explains why a system that "does memory well" is already more than halfway there: **it has solidified the hardest habits to form (remembering proactively, structurally, and reading on demand).** To complete it into a full engine, add enforced reflection, systematic promotion/retirement, and independent verification — that is, turn the latter three layers from "design intent" into an "enforced closed loop."

---

## 7. Common failure modes

While building, almost everyone hits the following pits; worth knowing in advance:

**Store but don't tend.** The most common failure. Memory store and retrieve are implemented, but not update, summarize, discard. The memory base first grows, then goes stale, and finally loses trust — riddled with expired and redundant information, it becomes an ornament. The cure is to treat "discard" as a first-class citizen from day one.

**Baseline bloat.** The always-on file keeps accruing, gets longer and longer, and eventually dilutes every session's attention and slows everything down. The cure is a hard line-count limit; over it, force content down a layer.

**Self-confirmation.** Lacking independent verification, the agent tends to endorse its own output and flawed work is rated acceptable. The cure is an independent, result-only verifier for critical output.

**Silently solidifying errors.** The reflection step writes to memory unsupervised, one wrong rule quietly enters the base and keeps misleading, hard to notice. The cure is the approval gate — propose before writing.

**Paper mechanisms.** All rules rely on "goodwill" and are forgotten in long sessions. The cure is to enforce the critical steps with lifecycle hooks.

**The improvement system becomes the failure source.** A hook-script error jams normal work. The cure is to make every automated step fail-safe — on error, allow silently.

**Chasing shadows.** Solidifying low-confidence accidents into rules, accumulating a pile of dubious "experience." The cure is signal grading — observe low-confidence signals only, don't solidify them.

---

## 8. Maturity self-assessment model

Finally, a ruler for judging where your agent stands on the self-improvement path.

- **L0 · Amnesia** — no cross-session memory, starting from zero each time. The vast majority of out-of-the-box assistants stop here.
- **L1 · Remembers** — has persistent memory, remembers facts and preferences across sessions. But memory is fed by hand and only grows. — **Layer one of the architecture is done.**
- **L2 · Remembers proactively** — the system actively captures signals worth keeping; memory is structured, indexed, loadable on demand. — **Layer one is solid.**
- **L3 · Reflects** — after a session it reflects systematically, refining episodes into semantics, with writes under approval. — **Layer two added.**
- **L4 · Promotes** — has a verification-count-driven promotion mechanism, solidifies mature experience into procedural memory (skills), and periodically retires expired content; critical steps are enforced by lifecycle hooks. — **Layer three and execution added.**
- **L5 · Self-verifies** — critical output is gated by an independent verifier, forming a produce–verify–fix loop; the whole system sustains its metabolism without intervention. — **All four layers present.**

Most people start at L2, "memory done pretty well." **Going from L2 to L5 is not about more memory but about adding the three loops of reflection, promotion, and verification — and turning them from "hoping the agent does it" into "institutionally must do it."** That is the entire path from "an assistant that remembers" to "an agent that self-improves."

---

## 9. Roadmap for building from scratch

Once you understand the principles, the remaining question is "what first, what next." The most common mistake is trying to build all four layers at once — the result is four half-finished layers and a system that never actually runs. The correct path is three phases, each ending with a **checkable acceptance criterion**; pass it before moving to the next.

### Phase 1: Get memory running (goal: L1 → L2, ~1–2 days)

1. Set up the directory structure from Mechanism 1's template: `CORE.md`, `INDEX.md`, `entries/`, `domains/`, `archive/`.
2. Write the first `CORE.md`: only three things — who you are / who you serve, three to five most-certain core preferences, and "the memory system's mechanism notes and file routing." When done, count the lines; over 100, cut.
3. Write the certain facts and preferences you can already think of into `entries/`, one per file in the memory format, registering each in `INDEX.md`. **Less is more:** write only what you are sure of; let the doubtful surface naturally in use.
4. Add to the agent's system instructions (or project rules): "At the start of every session, read CORE.md and INDEX.md, then read the relevant memory files by task relevance."
5. Add the proactive-memory trigger table: when you hear "I usually…," "from now on always…," "no, it should be…," proactively offer to record.

**Acceptance:** open a new session, give no prompt, and the agent's output automatically matches the preferences in the memory base; say "from now on always use X," and it proactively offers to save it as a memory.

### Phase 2: Wire up reflection and approval (goal: L2 → L3, ~1 week of tuning)

1. Solidify Mechanism 2's reflection prompt (save it as a skill/command, or fold it directly into the next step's hook).
2. If the runtime supports lifecycle hooks, configure the two hooks per Mechanism 5's pseudocode; if not, settle for writing "reflection is required before ending a substantial session" into the system instructions and accept that it will occasionally forget.
3. Enforce the approval gate strictly: reflection output always comes first as a diff proposal, written only after you confirm. **Your main job this week is to be the referee** — reject shadow-chasing proposals, confirm real signals, and the agent calibrates its signal threshold in the process.

**Acceptance:** for a full week, every substantial session ends with a reflection proposal; the proportion of low-confidence noise in proposals drops noticeably; you have rejected at least one wrong proposal (proving the approval gate works in real work).

### Phase 3: Complete promotion and verification (goal: L3 → L5, ongoing)

1. Set a review cadence (e.g., every two weeks), run the first review per Mechanism 3's decision-rule table, produce a review report, and write `.last-review`.
2. The first review usually surfaces promotion candidates: lift qualifying rules into `CORE.md`, and package a procedure run through twice or more into your first skill.
3. For your single most important class of deliverable (report, slides, web page… pick one), introduce Mechanism 4's independent verifier and run one full "produce → verify → fix" loop.
4. Thereafter, each review cycle checks: is CORE.md over the limit, is there anything in need of archiving that wasn't, is the verifier being bypassed.

**Acceptance:** the system reminds you to review without your prompting; at least one experience has completed the full "episodic → semantic → procedural" promotion; at least once a verifier rejected the producer's output and drove a fix.

The order of the three phases cannot be reversed: without phase one's memory foundation, reflection has nowhere to write; without phase two's signal accumulation, promotion has nothing to cook. **Run each layer hot in real use before building the next on top.**

---

## 10. Agent quick-reference card

This chapter is a condensed, directly-executable version for the agent. Human readers may print it as an operating checklist.

### Checklist A: Starting work (at every session start)

```
1. Read memory/CORE.md (in full)
2. Read memory/INDEX.md, tick the memory entries relevant to the current task
3. Load only the ticked entries/ files; if entering a specific domain, load domains/{domain}/CONTEXT.md
4. Check .last-review: over 14 days → propose a review to the user (propose once, don't nag)
5. Start working. Watch for "trigger signals" (see the decision tree), mark them in passing without breaking the main thread
```

### Checklist B: Wrapping up (before a substantial session ends)

```
1. Judge whether it is a substantial session (tool calls ≥ 10, or a formal deliverable produced) — otherwise just end
2. Run the reflection prompt: signal scan → compare and dedupe → output a diff proposal
3. Write only after user confirmation; list conflicts for adjudication, don't resolve them yourself
4. If a critical deliverable was produced and not yet verified: remind the user they can start an independent verification
5. If there is nothing to record, say so explicitly; don't manufacture fake signals
```

### Checklist C: Reviewing (periodic)

```
1. Go through each status: active memory in entries/, applying the promotion/retirement decision table
2. Promote: qualifying rules → add a line to CORE.md; qualifying procedures → merge into or create a skill
3. Retire: list candidates, move to archive/ after user confirmation
4. Count CORE.md's lines; over 100 must sink content
5. Output a review report, update .last-review
```

### Decision tree: should this signal be recorded?

```
Heard/observed a signal
│
├─ User explicitly corrected ("no", "use X", "from now on…")?
│    └─ Yes → high confidence. At session end, propose as a rule (confidence: high)
│
├─ User explicitly confirmed ("great", "just like that", "exactly what I wanted")?
│    └─ Yes → medium confidence. Related memory exists?
│              ├─ Yes → propose verified_count +1
│              └─ No  → propose as a best practice (confidence: medium)
│
├─ Unstated but recurring pattern (≥ 2 times)?
│    └─ Yes → low confidence. Propose as an observation (type: observation), not a rule
│
├─ Conflicts with existing memory?
│    └─ Yes → never edit or delete; list both for the user to adjudicate
│
└─ None of the above → don't record. Better to miss a weak signal than pollute the base
```

### Hard rules (never violate, at any time)

- Without confirmation, never write, modify, or delete any memory file
- The verifier must never touch the production process's reasoning chain
- On a hook/automation error, allow silently; never block normal work
- CORE.md's line limit is a hard constraint, not a suggestion

---

## Closing

A self-improving agent is, at bottom, an engineering problem about **compounding.** The quality of a single session's output depends on how strong the model is; but an agent's long-term value curve depends on whether it can distill, process, and build on the gains of every interaction while holding a quality floor. The former you can neither buy nor tune — that is the model vendor's business; the latter is entirely in your hands — that is a system you can build yourself.

And the beauty of this system is its **plainness and universality**: it needs no training, no GPUs, no dependence on any particular model — only a set of well-organized files, a few enforced rules, and the discipline of "approve rather than let run free." Understand the four-layer architecture and five mechanisms in this document, and you have the method to turn any forgetful assistant into a partner that understands you better the more you use it.

Models will get stronger generation by generation, but the answer to "how to make an agent compound from experience" is not in the model — it is in the system.

---

## Appendix: Glossary

| Term | Definition | First appears |
|------|------------|---------------|
| Self-improvement | Making an agent stronger with use via external memory, skills, and rules, without changing model weights | Ch. 1 |
| Episodic memory | A log of specific events recording "what happened"; the raw material of the memory pipeline | Ch. 2 |
| Semantic memory | Facts, preferences, and rules distilled from episodes; answers "what do I know" | Ch. 2 |
| Procedural memory | Operating procedures solidified into reusable skills; answers "how do I do it" | Ch. 2 |
| Consolidation pathway | The episodic → semantic → procedural direction of memory processing | Ch. 2 |
| Five operations | Store / Retrieve / Update / Summarize / Discard; doing only the first two is the most common failure | Ch. 2 |
| Verbal reinforcement | Writing environmental feedback as natural-language reflection into memory, replacing numeric reward (Reflexion) | Ch. 3 |
| Progressive disclosure | Load minimal context first, retrieve details on demand; the core principle of attention management | Ch. 5 · Mechanism 1 |
| Always-on baseline | The minimal core file loaded every session, with a hard line limit (CORE.md) | Ch. 5 · Mechanism 1 |
| Verified count | The number of times a memory has been re-confirmed; the quantitative basis for promotion | Ch. 5 · Mechanism 2 |
| Approval gate | The discipline of proposing a diff before writing memory, committing only after confirmation | Ch. 5 · Mechanism 2 |
| Promotion | The process by which repeatedly-verified experience is upgraded to a baseline line or a skill | Ch. 5 · Mechanism 3 |
| Archiving | Moving retired memory to an archive rather than deleting it, preserving recoverability | Ch. 5 · Mechanism 3 |
| Independent verifier | An acceptance role that sees only the artifact and criteria, not the production process | Ch. 5 · Mechanism 4 |
| Lifecycle hooks | A framework mechanism that forces actions at moments like session start/end | Ch. 5 · Mechanism 5 |
| Fail-safe | An automated step allowing silently when it errors, not blocking normal work | Ch. 5 · Mechanism 5 |
| Maturity model (L0–L5) | A six-level self-assessment ruler from "amnesia" to "self-verifying" | Ch. 8 |

---

## References

**Academic foundations**
- Shinn et al., *Reflexion: Language Agents with Verbal Reinforcement Learning* (2023) — verbal reinforcement; the Actor / Evaluator / Self-Reflection triad
- Madaan et al., *Self-Refine: Iterative Refinement with Self-Feedback* (2023) — the generate–critique–refine loop

**Memory architecture**
- *Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers* — the episodic/semantic/procedural split and the consolidation pathway
- *Memory Beyond Recall: A Dual-Process Cognitive Memory System for Self-Evolving LLM Agents*
- ICLR 2026 Workshop, *MemAgents: Memory for LLM-Based Agentic Systems* — the store/retrieve/update/summarize/discard operations
- *AI Agent Memory: Types, Implementation, Challenges & Best Practices* (2026)

**Engineering practice**
- *Self-Improving Agents: Loop Engineering Guide* (2026) — the four-layer compounding stack, verifier-over-self-critique, layered memory, "propose before writing"
- *claude-reflect-system* (open-source project) — three-level confidence signals, backup and rollback
- *claude-self-improving-skills* (open-source project) — skill distillation and retirement loop
- *Agent Reflection: How AI Agents Self-Improve* (2026); *AI Agent Reflection and Self-Evaluation Patterns* — surveys of reflection and self-evaluation patterns

---

> This English methodology is a faithful translation and light adaptation of the Chinese original ([构建自我改进的AI智能体.md](构建自我改进的AI智能体.md)), drafted with heavy AI assistance and refined through the author's daily practice.
