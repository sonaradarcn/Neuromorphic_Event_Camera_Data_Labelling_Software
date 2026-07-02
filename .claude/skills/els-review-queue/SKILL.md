---
name: els-review-queue
description: Summarize and manage the uncertain auto-annotation cases (review queue) produced by Event Label Studio. Use when the user wants to inspect or triage uncertain auto-label results.
allowed-tools:
  - mcp__event_label_studio__get_session_state
  - mcp__event_label_studio__get_review_queue
  - mcp__event_label_studio__export_labels
---

# Event Label Studio — Review Queue

Use this skill when the user asks to inspect or work through the uncertain cases
from an auto-annotation run.

## Rules

1. Get the session snapshot with `get_session_state(session_id)` (status, counts).
2. Call `get_review_queue(session_id, limit)` and present a compact list: each
   item's `candidate_id`, `reason` (e.g. neighbor_risk / fragmentation_score /
   medium_confidence), `confidence`, `time_window_us`, and `roi`.
3. Group items by reason so the user sees the dominant failure modes.
4. Do **not** accept or reject items on the user's behalf unless they explicitly
   instruct it; keep unresolved items visible.
5. If the user wants to finalize, call `export_labels(session_id)` and report how
   many review items remain unresolved (the export warns about these).
