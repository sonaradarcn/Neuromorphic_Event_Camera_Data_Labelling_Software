# Selection tools

Labelling always happens in two stages: first you **select** a group of events, then you
**assign** a label to them. This page covers the first stage — the tools for choosing
which events you mean. Assigning labels is covered in
[Managing labels](labels.md).

## The tools on the toolbar

The selection tools live on the **toolbar**. Click a tool to switch to it, or press its
keyboard letter.

<figure markdown="span">
  ![The selection tools on the toolbar](../assets/08-toolbar.png){ .glb }
  <figcaption>The selection tools: <strong>Pan</strong>, <strong>Box</strong>, <strong>Lasso</strong> and <strong>Wand</strong>. The <strong>Circle</strong> tool appears in the XY view.</figcaption>
</figure>

| Tool | Key | Where | What it does |
| --- | --- | --- | --- |
| **Pan** | — | 3D and XY | The default. Moves the view; a single click inspects one point. |
| **Box** | ++b++ | 3D and XY | Drag a rectangle to select the events inside it. |
| **Circle** | ++c++ | XY only | Paint a circular brush over events to select them. |
| **Lasso** | ++l++ | 3D and XY | Draw a freehand shape to select the events inside it. |
| **Wand** | ++w++ | 3D only | Grows a selection from a single click. See [The magic wand](wand.md). |

!!! note "Some tools are view-specific"
    The **Circle** tool only appears in the **XY** view, and the **Wand** only works in
    the **3D** view. If you cannot see a tool, switch views first.

## Box selection

1. Click **Box** (or press ++b++).
2. Drag a rectangle across the events you want. → The events inside are selected and
   highlighted.

<figure markdown="span">
  ![A box selection over the 3D cloud](../assets/12-box-selection.png){ .glb }
  <figcaption>A box selection. Everything inside the rectangle becomes selected.</figcaption>
</figure>

## Lasso selection

1. Click **Lasso** (or press ++l++).
2. Draw a freehand outline around the events you want, then release. → The events inside
   the shape are selected.

<figure markdown="span">
  ![A lasso selection over the cloud](../assets/13-lasso-selection.png){ .glb }
  <figcaption>A lasso selection follows whatever shape you draw — useful for awkward outlines.</figcaption>
</figure>

## Circle selection (XY only)

1. Switch to the **XY** view.
2. Click **Circle** (or press ++c++).
3. Set the **Radius** slider to choose the brush size.
4. Drag over the events to paint them into the selection.

## Combining selections with modifiers

By default, each new selection **replaces** the last one. Hold a key while you select to
combine them instead.

| While selecting… | Result |
| --- | --- |
| Plain click / drag | **Replace** the current selection. |
| Hold ++shift++ | **Add** to the current selection. |
| Hold ++ctrl++ | **Subtract** from the current selection. |

!!! tip "Build up tricky objects"
    Start with a rough box, then hold ++shift++ to add the bits you missed, and hold
    ++ctrl++ to trim off anything you caught by mistake. (On a Mac, use ++cmd++ in place
    of ++ctrl++.)

## Selecting through the depth

In the 3D view, a screen-space selection normally catches only the points nearest the
camera. Tick the **Through** checkbox to make the selection reach **through the full
depth** of the cloud, catching every point behind your shape as well.

- **Through off** — selects only the front-facing points you can see.
- **Through on** — selects everything the shape covers, front to back.

## Handy selection commands

| Command | How | What it does |
| --- | --- | --- |
| **Select All** | ++ctrl+a++ or **Edit → Select All** | Selects every visible event. |
| **Deselect** | ++esc++ | Clears the current selection. |
| **Clear Selected** | **Clear Selected** button (left panel) | Removes the labels from the selected events. |

!!! warning "Deselect vs Clear Selected"
    ++esc++ only **deselects** — it lets go of the highlighted events and changes no
    labels. **Clear Selected** actually **removes the labels** from those events. See
    [Managing labels](labels.md).

---

Next: [The magic wand](wand.md) or [Managing labels](labels.md).
