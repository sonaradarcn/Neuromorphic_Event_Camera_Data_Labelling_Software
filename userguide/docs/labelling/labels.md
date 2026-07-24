# Managing labels

A **label** is a class you assign to events — for example "Vehicle", "Pedestrian" or
"Noise". This page covers everything about labels: creating them, choosing which one is
active, applying them to a selection, clearing them, and reading the counts. All of this
happens in the **Labels** section of the left panel.

<figure markdown="span">
  ![The left panel with Dataset, Statistics and Labels](../assets/09-left-panel.png){ .glb }
  <figcaption>The left panel. <strong>Labels</strong> is at the bottom; <strong>Statistics</strong> is above it.</figcaption>
</figure>

## Create a label

New projects start with **no labels**, so you make your own.

1. In the **Labels** section, click the **New label…** box.
2. Type a class name, for example `Vehicle`.
3. Press ++enter++ (or click the **+**). → A coloured chip with that name appears in the
   list.

<figure markdown="span">
  ![The left panel after creating a Vehicle label](../assets/15-labels-panel.png){ .glb }
  <figcaption>A new "Vehicle" label. Its colour is chosen automatically.</figcaption>
</figure>

Repeat to add as many classes as you need.

## Choose the active label

The **active** label is the one that gets applied when you assign a selection. Only one
label is active at a time.

- **Click a chip** in the label list to make it active, **or**
- Press ++1++, ++2++ or ++3++ to make the **first**, **second** or **third** label the active one.

## Assign a label to a selection

Once you have [selected some events](selection.md) and chosen the active label:

- Press ++enter++, **or**
- Click **Assign Selected** in the **Labels** section.

→ The selected events take on the active label's colour. The button shows a count in
brackets, for example **Assign Selected (1 240)**, telling you how many events will be
labelled.

## Clear labels from a selection

To remove the labels from events you have selected:

- Press ++delete++ or ++backspace++, **or**
- Click **Clear Selected** in the **Labels** section.

→ Those events become **unlabelled** again. This does not delete the label class itself.

## Clear every label at once

To wipe all labels from the whole recording, use **Clear all labels**. The app asks you
to confirm first:

> Every event becomes unlabelled.

!!! warning "This affects the whole recording"
    **Clear all labels** removes labels from *every* event, not just your selection. Use
    it only when you want to start the labelling over.

## Delete a label class

To remove a class from the list entirely, delete the label. The app asks you to confirm
with the label's name:

> Delete label "Vehicle"? This cannot be undone.

## Read the counts

Two places tell you how your labelling is going.

### Statistics (left panel)

The **Statistics** section shows:

- **Total** — the total number of events in the visible window.
- **Unlabelled** — how many of them still have no label.

### Label Histogram (right panel)

The **Label Histogram** in the right panel shows a bar for each class, counting the
events assigned to it. It updates as you label.

<figure markdown="span">
  ![The Label Histogram populated with counts](../assets/15b-label-histogram.png){ .glb }
  <figcaption>The Label Histogram. Each bar counts the events carrying that label.</figcaption>
</figure>

## Inspect a single point

With the **Pan** tool active, click a single event to see its details in a tooltip.

<figure markdown="span">
  ![A tooltip for a single event](../assets/16-point-tooltip.png){ .glb }
  <figcaption>The single-point tooltip shows the event's id, label and polarity.</figcaption>
</figure>

The tooltip shows:

- **Event id** — the event's number.
- **Label** — its current label, if any.
- **Polarity** — **ON (1)** or **OFF (0)**.

It also offers **Focus**, **Apply** and **Clear** actions for that point.

## Undo and redo

Nothing is permanent until you export, so labelling is safe to experiment with.

| Action | How |
| --- | --- |
| **Undo** | ++ctrl+z++, the toolbar Undo button, or **Edit → Undo**. |
| **Redo** | ++ctrl+y++, the toolbar Redo button, or **Edit → Redo**. |

!!! tip "Everything is undoable"
    Every labelling action can be undone, including edits made by the AI assistant. If
    something goes wrong, press ++ctrl+z++ until it is back to how you wanted it.

---

Next: [Ranges & filters](filters.md) or [Propagation tracking](tracking.md).
