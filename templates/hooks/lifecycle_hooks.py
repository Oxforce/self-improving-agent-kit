"""Lifecycle hooks — framework-agnostic reference implementation.

Turns the critical steps from "goodwill" into "process". Two hooks:
  1. Session start: inject a "read memory first" reminder + overdue-review status
  2. Session end: for substantial sessions, force reflection before ending

Three defenses, all required:
  - Complexity threshold: don't interrupt pure chat / trivial tasks
  - One-shot marker: block at most once per session to avoid loops
  - Fail-safe: if the hook itself errors, allow silently — never block real work

Adaptation notes (this file is pseudocode-style reference, not directly runnable):
  - Claude Code: map to the SessionStart / Stop hook events, emitting
    additionalContext / decision:block as JSON
  - Cursor: map to the corresponding event scripts in hooks.json
  - Custom framework: map to session middleware
"""

from datetime import date

MEMORY_DIR = "memory"
REVIEW_FILE = f"{MEMORY_DIR}/.last-review"
REVIEW_INTERVAL_DAYS = 14
SUBSTANTIAL_TOOL_CALLS = 10


def days_since_last_review() -> int:
    with open(REVIEW_FILE, encoding="utf-8") as f:
        last = date.fromisoformat(f.read().strip())
    return (date.today() - last).days


def on_session_start(context):
    """Hook 1: inject a memory reminder at session start."""
    try:
        days = days_since_last_review()
        reminder = (
            f"Read {MEMORY_DIR}/CORE.md and {MEMORY_DIR}/INDEX.md before starting. "
            f"It has been {days} days since the last memory review."
        )
        if days > REVIEW_INTERVAL_DAYS:
            reminder += " Overdue — consider scheduling a review this session."
        return context.inject(reminder)
    except Exception:
        return context.allow()  # fail-safe: on error, allow silently


def on_session_end(context):
    """Hook 2: block session end to force reflection."""
    try:
        substantial = context.tool_call_count >= SUBSTANTIAL_TOOL_CALLS
        already_done = context.has_marker("reflection_done")
        if substantial and not already_done:
            context.set_marker("reflection_done")  # block at most once per session
            return context.block(
                "Before ending, run a reflection "
                "(templates/prompts/reflection.md); finish it first."
            )
        return context.allow()
    except Exception:
        return context.allow()  # same: the improvement system must never jam real work
