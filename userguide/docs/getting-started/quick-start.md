# Quick start: your first labels

This page walks you through labelling your very first object, from a cold start to a
saved file, in about **ten minutes**. Follow every step in order — nothing is assumed.

By the end you will have imported a recording, created a label, selected an object,
assigned the label to it, and exported the result.

!!! note "Before you begin"
    Make sure the app is [installed](installation.md) and
    [running](launching.md). You should see Event Label Studio open in your browser at
    **http://127.0.0.1:5173**.

## Step 1 — Start from the empty screen

When the app opens with no project loaded, you see a mostly empty window with the menu
bar along the top.

<figure markdown="span">
  ![The empty Event Label Studio window before a project is loaded](../assets/01-landing-empty.png){ .glb }
  <figcaption>The landing screen. Everything starts from the <strong>File</strong> menu.</figcaption>
</figure>

## Step 2 — Import a recording

1. Click **File → Import…** in the menu bar. → A file picker opens.
2. Choose one of your `.es` recordings and confirm. → A **Name project** dialog
   appears.
3. Type a short name for this project, for example `my-first-project`, then confirm.

<figure markdown="span">
  ![The Name project dialog asking for a project name](../assets/05-name-project-dialog.png){ .glb }
  <figcaption>The <strong>Name project</strong> dialog. The name is how you will find this project later.</figcaption>
</figure>

!!! tip "Names create separate projects"
    Importing the **same** recording under a **different** name makes an independent
    project. If you type a name that already exists, the app tells you:
    *"A project with this name already exists — it will be opened instead of
    re-imported."*

The app now loads the recording. You will see short progress messages such as
*"Opening dataset"*, *"Loading points"* and *"Building GPU buffers"*, with the elapsed
time shown. This can take a moment for large recordings.

## Step 3 — Look at your recording in 3D

When loading finishes, your recording appears as a cloud of points in the **3D view**.
Each point is a single event, positioned by its horizontal position (x), vertical
position (y) and time (t).

<figure markdown="span">
  ![A recording loaded in the 3D view](../assets/06-project-3d.png){ .glb }
  <figcaption>A recording shown as a 3D point cloud. Time runs along one axis, so moving objects appear as streaks.</figcaption>
</figure>

To move around the cloud:

- **Rotate (orbit):** hold the left mouse button and drag.
- **Zoom:** roll the mouse wheel.
- **Pan:** drag with the middle mouse button.

Turn the cloud until you can pick out a moving object — it usually looks like a diagonal
streak of points.

## Step 4 — Create a label

New projects start with **no labels**, so you make the first one yourself.

1. Look at the **left panel**. Find the **Labels** section near the bottom.
2. Click the **New label…** box, type a class name such as `Vehicle`, then press
   ++enter++. → A coloured chip named "Vehicle" appears in the list.

<figure markdown="span">
  ![The left panel showing a new Vehicle label](../assets/15-labels-panel.png){ .glb }
  <figcaption>The left panel after creating a "Vehicle" label. Its colour is assigned automatically.</figcaption>
</figure>

The label you just created is now the **active** label — the one that will be applied
when you assign a selection.

## Step 5 — Select the object

1. On the **toolbar**, click the **Box** tool (or press ++b++).
2. Drag a rectangle around the object you found in Step 3. → The points inside turn to
   the selection highlight.

<figure markdown="span">
  ![A box selection drawn over part of the 3D cloud](../assets/12-box-selection.png){ .glb }
  <figcaption>A box selection. Only the points inside the rectangle are selected.</figcaption>
</figure>

!!! tip "Missed some points?"
    Hold ++shift++ and drag again to **add** more points to the selection. Hold
    ++ctrl++ and drag to **remove** points. A plain drag replaces the selection.

## Step 6 — Assign the label

With your object selected, give it the "Vehicle" label:

- Press ++enter++, **or**
- Click the **Assign Selected** button in the **Labels** section.

→ The selected points take on the label's colour. You have just labelled your first
object.

## Step 7 — Check the Label Histogram

Open the **right panel** and look at the **Label Histogram**. It shows how many events
now carry each label.

<figure markdown="span">
  ![The Label Histogram showing counts for the Vehicle label](../assets/15b-label-histogram.png){ .glb }
  <figcaption>The Label Histogram. Each bar counts the events assigned to that label.</figcaption>
</figure>

The **Statistics** section of the left panel also updates, showing the **Total** number
of events and how many are still **Unlabelled**.

## Step 8 — Made a mistake? Undo

If you labelled the wrong points, press ++ctrl+z++ to **Undo**. Press it again to step
further back. To redo, press ++ctrl+y++. Every labelling action can be undone, so feel
free to experiment.

## Step 9 — Export your labels

When you are happy, export your labels to a file. (Your labelling is kept in the project automatically as you go; exporting produces a file for use elsewhere.)

1. Click **File → Export Labels…**. → The export dialog opens.
2. Tick the formats you want: **.npz (labels)**, **.ply (point cloud)** or
   **.csv (table)**.
3. Confirm the export.

!!! note "About the keyboard shortcut"
    The menu shows ++ctrl+e++ next to **Export Labels…**, but that shortcut is not
    active in this build. Always use **File → Export Labels…** from the menu.

That is the full loop: **import → label → export**. Congratulations!

## Where to go next

<div class="grid cards" markdown>

-   :material-view-dashboard-outline: __Learn the screen__

    A guided tour of every part of the window. See
    [The interface at a glance](interface.md).

-   :material-cursor-default-click: __More ways to select__

    Box, circle and lasso tools, plus add/subtract modifiers. See
    [Selection tools](../labelling/selection.md).

-   :material-tag-multiple: __Work with several labels__

    Create classes, switch between them and manage them. See
    [Managing labels](../labelling/labels.md).

-   :material-auto-fix: __Label a whole object in one click__

    The magic wand grows a selection from a single point. See
    [The magic wand](../labelling/wand.md).

</div>
