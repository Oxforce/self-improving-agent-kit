---
type: lesson
confidence: high
verified_count: 2
created: 2026-07-10
last_verified: 2026-07-18
scopes: [delivery, slides]
status: active
---

## What

Before delivering any multi-page document (slides/PDF/report), verify that page numbers are continuous and the table of contents matches the body.

## Why

2026-07-10 a quarterly report shipped with TOC page numbers misaligned with the body; root cause was trimming sections without refreshing the TOC.

## How

As the last step before delivery: check each TOC entry against the body page; force-regenerate the TOC after any section edit.
