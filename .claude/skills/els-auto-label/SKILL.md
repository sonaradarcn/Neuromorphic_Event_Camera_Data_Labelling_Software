---
name: els-auto-label
description: Calibration-first autonomous annotation of an Event Label Studio recording via the local MCP server — learn the user's labeling preferences from their own labels, propose tracklets, judge them visually against exemplars, densely label, and grade against ground truth when available. Use when the user asks to auto-label / batch-label a recording.
allowed-tools:
  - mcp__event_label_studio__calibrate_project
  - mcp__event_label_studio__launch_visible_session
  - mcp__event_label_studio__propose_tracklets
  - mcp__event_label_studio__render_tracklet_film
  - mcp__event_label_studio__apply_tracklet_decisions
  - mcp__event_label_studio__evaluate_session_vs_gt
  - mcp__event_label_studio__get_session_state
  - mcp__event_label_studio__commit_session_labels
  - mcp__event_label_studio__profile_dataset
  - Read
---

# Event Label Studio — Auto Label (v2, calibration-first)

Validated on rain (13M-event human GT, held-out grading): geometry P=0.995–0.997,
R=0.96–0.99 event-level; exemplar-based class judgment 6/6 blind frames.

You are the **vision judge** in a calibrated pipeline. The backend does all
geometry (dense, full-resolution); you only compare candidates against the
user's own labeled exemplars. **Never request raw event arrays.**

## The loop

1. `calibrate_project(dataset_id)` — REQUIRED once per project. Learns
   acceptance rules + class priors + renders per-class exemplar strips from the
   user's own labels. If it returns `no_labeled_region`, the project has no
   human labels to align to: fall back to propose-and-review only, using a
   calibration from a *similar* labeled project only if the user approves.
2. `launch_visible_session(dataset_id)`.
3. `propose_tracklets(session_id, t_start_ms, t_end_ms)` — returns candidates
   split into `accept` (passed the user-derived rules) and `review` bands.
4. For every tracklet you intend to label AND every review-band tracklet:
   `render_tracklet_film(session_id, id)`, then **Read** the film PNG *and*
   the exemplars PNG. Judge by comparison: which class exemplar does it match?
   Is it a coherent object or noise/rain? If the film shows DIFFERENT vehicles
   at different times (merged tracklet), split your decision by time range.
5. `apply_tracklet_decisions(session_id, [{"id","class_id",("t_start_s","t_end_s")}])`
   — omit rejected tracklets. Labels are dense (every event of the component).
6. If the range has human labels: `evaluate_session_vs_gt(session_id, ...)` and
   REPORT precision/recall/class-accuracy honestly.
7. `commit_session_labels(session_id)` ONLY after judging is complete (and
   after the user confirms, when they are present).

## Rules

- Precision beats recall (the user's supervisor: 90% with noise is worse than
  80% clean). When unsure about a tracklet, reject or leave for review.
- Judge review-band tracklets too — that band is where missed small/fragmented
  objects live (it bounds the recall loss).
- Class names come from the project schema returned by calibration
  (`class_names`) — never invent classes.
- Report at the end: accepted/rejected counts, events labeled, evaluation
  metrics if graded, and anything you were unsure about.
