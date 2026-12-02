# Self-Improving Agent Kit

**Make any LLM agent smarter with every session — no fine-tuning, no GPUs, no vendor lock-in. Just organized files and enforced loops.**

[中文文档](README_zh.md) · [Full methodology (en)](docs/methodology_en.md) · [方法论全文 (zh)](docs/构建自我改进的AI智能体.md)

> **Status: Stable Reference (`v0.1.0`)** — Complete, self-contained methodology and templates; no breaking updates or frequent churn planned. Works with `CLAUDE.md`, `AGENTS.md` (Codex / Antigravity / Cursor), or any file-reading agent runtime.

---

## The problem

Every AI assistant has the same amnesia: what you taught it this session is gone the next. Corrections get repeated. Preferences get re-explained. Verified workflows get re-invented.

## The insight

**Improvement happens in the system, not in the model.** The model's weights never change — what changes is the set of files it reads before it works: its memory, its skills, its rules. Because the "learning" lives in plain files, it is auditable, reversible, portable across machines, and survives model upgrades.

This is not a framework or a library. It is a set of battle-tested templates and prompts implementing a four-layer loop:

```
┌─ Layer 4: VERIFY ──── independent check of outputs (no self-grading)
│      ↑ feedback
├─ Layer 3: PROMOTE ─── verified lessons get upgraded, stale ones retired
│      ↑ consolidate
├─ Layer 2: REFLECT ─── after each session, distill lessons into language
│      ↑ trigger
└─ Layer 1: REMEMBER ── layered file memory, loaded before every session
```

Grounded in the cognitive-science split of episodic / semantic / procedural memory, and in Reflexion (Shinn et al. 2023) & Self-Refine (Madaan et al. 2023).

## Quick start (5 minutes)

**Get the kit:**

```bash
git clone https://github.com/Oxforce/self-improving-agent-kit.git
```

1. **Copy the memory templates into your project:**

```
your-project/
└── memory/
    ├── CORE.md          ← from templates/memory/CORE.example.md (edit it)
    ├── INDEX.md         ← from templates/memory/INDEX.example.md
    ├── entries/         ← one memory per file, see examples
    ├── domains/         ← domain-specific context, loaded on demand
    └── archive/         ← retired memories go here, never deleted
```

2. **Tell your agent to load memory first.** Add to your system instructions / project rules (Claude Code `CLAUDE.md`, `AGENTS.md` for Codex / Antigravity / Cursor, Cursor rules, or any agent framework):

> At the start of every session, read `memory/CORE.md` and `memory/INDEX.md`, then load only the entries relevant to the current task.

3. **Reflect at the end of substantial sessions.** Run [`templates/prompts/reflection.md`](templates/prompts/reflection.md). It scans the session for signals (corrections > confirmations > observations), dedupes against existing memory, and outputs a **diff proposal — nothing is written without your approval.**

4. **Review periodically.** Every 1–2 weeks, apply the promotion rules (below) to each entry: promote verified lessons into `CORE.md` or into a reusable skill, archive stale ones.

5. **Verify key deliverables.** Spawn a fresh session with [`templates/prompts/verifier.md`](templates/prompts/verifier.md) — it sees only the artifact and the acceptance criteria, never the producer's reasoning. Independent verification consistently beats self-critique.

6. **(Optional) Enforce the loop with lifecycle hooks.** [`templates/hooks/lifecycle_hooks.py`](templates/hooks/lifecycle_hooks.py) is a reference implementation: inject a memory reminder at session start, block session end until reflection is done. Fail-safe by design — hook errors never block real work. *(Practice note: in high-frequency daily workflows, replacing a blocking session-end hook with manual reflection plus a scheduled weekly review often lowers friction while keeping the same loop.)*

## Promotion rules (the metabolism)

| Verdict | Conditions (all) | Action |
|---------|------------------|--------|
| Promote to CORE | verified ≥ 3 times, ≥ 2 scopes, fits one line | Add line to CORE.md, mark entry `promoted` |
| Promote to skill | multi-step flow, worked end-to-end ≥ 2 times | Merge into existing skill or create one |
| Keep | verified/used within 30 days | — |
| Retire candidate | unused 90 days, or project ended | Move to `archive/` after approval |
| Retire now | contradicted by newer memory | Archive, note the supersession |

## Hard rules

- Never write/modify/delete memory without approval (prevents silent error-compounding)
- The verifier never sees the producer's reasoning chain
- Hooks fail open: on error, allow — the improvement system must never break real work
- `CORE.md` has a hard line limit (~100). It is an attention budget, not a suggestion.

## What's inside

```
templates/            # English templates
├── memory/          # CORE, INDEX, entry examples with YAML front matter
├── prompts/         # reflection.md, verifier.md — copy-paste ready
└── hooks/           # lifecycle_hooks.py — framework-agnostic reference
templates_zh/         # 中文版模板,结构与 templates/ 完全相同
docs/
├── methodology_en.md               # full methodology (English)
└── 构建自我改进的AI智能体.md   # full methodology (Chinese, ~13k words)
```

## Maturity model — where is your agent?

**L0 amnesia** → **L1 remembers** → **L2 remembers proactively** → **L3 reflects** → **L4 promotes & retires** → **L5 self-verifies**

Most "agents with memory" are stuck at L1–L2. The gap to L5 is not more memory — it is the reflect / promote / verify loops, enforced by process instead of goodwill.

## License & support

Code & templates: [MIT](LICENSE). Documentation (`docs/`): [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

Created by **Haning** (GitHub [@Oxforce](https://github.com/Oxforce) · [haning.me](https://haning.me)) — I write about building practical AI agent systems.
If this saved you time: [buy me a coffee](https://ifdian.net/a/haning) ☕

> Transparency: the methodology doc was drafted with heavy AI assistance and refined & verified through the author's daily practice — which is exactly what this kit is about.
