# Propagation tracking

**Propagation tracking** follows an object through the recording, so you do not have to
re-select it in every frame. You label the object once in a clear frame, and the tracker
carries that label forward (or backward) through time.

Like the [magic wand](wand.md), this is an **optional shortcut** built on top of the
manual [selection tools](selection.md). Those tools always work; propagation just saves
you from repeating yourself. The controls live in the **Propagate Track** panel on the
right.

<figure markdown="span">
  ![The Propagate Track panel showing Create track, Direction and Propagate](../assets/18-propagate-panel.png){ .glb }
  <figcaption>The Propagate Track panel in the right-hand panel.</figcaption>
</figure>

## The basic workflow

1. Move to a **clear frame** where your object is easy to see and separate.
2. Select the object (the [wand](wand.md) or [lasso](selection.md) both work well).
3. In the **Propagate Track** panel, click **Create track**. The tracker remembers your
   selection as the starting point.
4. Choose a **Direction** — **Forward** (later in time) or **Backward** (earlier in
   time).
5. Click **Propagate**. The tracker steps through the recording, labelling the object
   frame by frame.

As it runs, the panel shows live figures for the track:

| Figure | Meaning |
| --- | --- |
| **Events** | How many events have been labelled so far. |
| **Slices** | How many time slices (frames) it has covered. |
| **Span** | The stretch of time the track now covers. |
| **Confidence** | How sure the tracker is about the current step. |

## It pauses instead of guessing

The tracker is deliberately cautious. Rather than risk labelling the wrong thing, it
**stops and asks you** when it is unsure. When it pauses, the panel tells you why. The
possible reasons are:

- **low confidence**
- **nearby similar target (crossing/merge) — paused**
- **no events (target lost)**
- **reached recording edge**
- **reached step limit**
- **reached size cap**

!!! info "Why pausing is a good thing"
    A tracker that never stops will happily jump onto the wrong object when two objects
    cross. Pausing keeps your labels correct and puts you in control.

## Choosing between candidates

When the tracker is unsure because there are **several possible objects** to continue
on (for example two objects crossing), it shows a **candidate list**.

1. **Click a candidate** in the list. It is highlighted in the view so you can see which
   object it is.
2. When you have found the right one, click **Use this candidate & continue**. The
   tracker resumes on that object.

## Re-seeding at a paused frame

If the tracker has drifted or lost the object, you can point it at the object again:

1. At the paused frame, **select the object yourself** (wand or lasso).
2. Click **Use selection as keyframe**. This re-seeds the track from your fresh
   selection and continues from there.

## Finishing or discarding a track

- Click **Freeze** to end the track and **keep** the labels it has created.
- Click **Cancel** to end the track and **discard** its labels.

## Recommended two-stage workflow

For the cleanest results, work in two passes:

1. **Propagate in the XY view.** The 2D image-plane view makes it easy to follow an
   object frame by frame.
2. **Fix the misses in 3D with the lasso.** Switch to the 3D view and use the
   [lasso](selection.md) to pick up any events the tracker missed around the object.

!!! tip
    Every propagation edit goes onto the normal undo history. If a track goes wrong,
    press ++ctrl+z++ to undo it.

## Related pages

- [The magic wand](wand.md) — the fastest way to make the initial selection.
- [Selection tools](selection.md) — the lasso for the clean-up pass.
- [What the AI mode does](../ai/overview.md) — a larger-scale optional assistant.
