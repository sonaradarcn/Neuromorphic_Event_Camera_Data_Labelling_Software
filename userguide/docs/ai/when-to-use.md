# When to use it (and when not to)

The [AI mode](overview.md) is powerful on the right recording and unhelpful on the
wrong one. This page helps you decide before you spend any time — or any of your AI
assistant's budget — on it.

## The quick decision guide

| Your recording | AI mode? | Why |
| --- | --- | --- |
| **Static (fixed) camera** | :material-check: Good | Objects sit still against a steady background, so they are easy to separate. |
| **Sparse events** | :material-check: Good | Each object is a clean, separate cluster the geometry stage can isolate. |
| **Objects resemble your labelled examples** | :material-check: Good | Calibration matches new objects against your examples, so similar-looking objects are labelled well. |
| **Moving camera** | :material-close: Poor | Camera motion fills the frame with events; the geometry stage merges everything together. |
| **Dense events** | :material-close: Poor | Objects touch and overlap, so they cannot be told apart. |
| **Heavy noise** | :material-close: Poor | Noise bridges objects into one blob. |

## What happens on a poor recording

The AI's first job is a **geometry stage** that separates the recording into candidate
objects. On dense or camera-motion recordings that stage **cannot** pull objects apart —
it merges the whole scene into one mass. When that happens the assistant **declines to
label** rather than guess. This is the correct, safe behaviour.

!!! note "Declining is a feature, not a failure"
    A tool that labels confidently on data it cannot separate would fill your project
    with wrong labels. The assistant stopping is protecting your dataset.

## What to do instead

On a poor-fit recording, label by hand. The **manual tools always work, at any
density**:

- [Box, circle and lasso](../labelling/selection.md) — select any group of events
  directly.
- [Propagation tracking](../labelling/tracking.md) — follow one object through time.

These are the main way to label; the wand and AI are shortcuts for when conditions
allow.

## A note on cost

!!! warning "The AI assistant uses its own budget"
    Running the assistant takes real **time** and, depending on the assistant,
    **tokens** from its own budget. On a recording that is a poor fit, that effort is
    wasted because the assistant will decline. Check the guide above first, and label
    poor-fit recordings by hand.

## Related pages

- [What the AI mode does](overview.md)
- [Running an AI labelling session](using.md)
- [The magic wand](../labelling/wand.md#when-the-wand-works-and-when-it-does-not) — the
  same sparse-vs-dense rule applies.
