---
type: preference        # fact / preference / lesson / observation
confidence: high        # high (from a correction) / medium (from a confirmation) / low (from observation)
verified_count: 3
created: 2026-07-06
last_verified: 2026-07-20
scopes: [writing, reports]
status: active          # active / promoted / archived
---

## What

Always write dates in ISO 8601 format (YYYY-MM-DD) in documents.

## Why

2026-07-06 the user corrected an ambiguous "07/06" date; ISO format is unambiguous across locales.

## How

Before generating or editing any dated text, normalize dates to YYYY-MM-DD; leave code/string literals as their format requires.
