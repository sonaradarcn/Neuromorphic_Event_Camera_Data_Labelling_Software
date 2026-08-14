# Event Label Studio — User Guide

Welcome! **Event Label Studio** (ELS) is a tool for **labeling event-camera
recordings**. It lets you give every event in a recording a label — for example
"car", "pedestrian" or "noise" — by showing the recording as an interactive
three-dimensional point cloud that you can rotate, select and paint.

This guide is written for people who have **never used the software before**. Every
task is broken into small numbered steps, and most screens are shown in a picture. You
do not need any programming knowledge to follow it.

<figure markdown="span">
  ![Event Label Studio showing a recording in the 3D view](assets/06-project-3d.png){ .glb }
  <figcaption>Event Label Studio with a recording loaded in the 3D view.</figcaption>
</figure>

## How it works, in three animations

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m9-sensor.html" title="Animation: what a neuromorphic camera is" loading="lazy"></iframe>
  <figcaption>An ordinary camera reads out the whole sensor on a clock. A neuromorphic camera does not: each pixel watches its own brightness and reports, on its own and to the microsecond, only when that brightness changes.</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m1-concept.html" title="Animation: why the time axis matters" loading="lazy"></iframe>
  <figcaption>Flatten a recording into a picture and the two objects blend together; give the events their own time axis and they fall into separate layers.</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m8-workflow.html" title="Animation: one labeling session, end to end" loading="lazy"></iframe>
  <figcaption>One labeling session from start to finish: load a recording, define the classes, filter, choose how to label, review, export.</figcaption>
</figure>

All three animations play on their own and loop. Click one to pause or resume it.

## What can you do with it?

<div class="grid cards" markdown>

-   :material-cursor-default-click: __Select and label events by hand__

    Draw boxes, circles or lasso shapes around groups of events and assign them to a
    label. See [Selection tools](labelling/selection.md).

-   :material-auto-fix: __Label a whole object in one click__

    The **magic wand** grows a selection from a single click to cover a whole moving
    object. See [The magic wand](labelling/wand.md).

-   :material-motion-play: __Follow an object through time__

    **Propagation tracking** follows an object across the recording so you don't have
    to re-select it in every frame. See [Propagation tracking](labelling/tracking.md).

-   :material-robot-happy: __Let an AI assistant help__

    The optional **AI mode** learns from the labels you have already made and labels
    the rest for you. See [What the AI mode does](ai/overview.md).

-   :material-export: __Export for machine learning__

    Save your labels as `.npz`, `.ply` or `.csv`, ready to train a model. See
    [Exporting labels & data](projects/export.md).

</div>

## New here? Start with these

1. [Requirements & installation](getting-started/installation.md) — what you need and
   how to set it up.
2. [Launching the app](getting-started/launching.md) — how to start the software.
3. [Quick start: your first labels](getting-started/quick-start.md) — label your first
   object in about ten minutes.
4. [The interface at a glance](getting-started/interface.md) — a tour of every part of
   the screen.

!!! tip "How to read this guide"
    The pages are grouped along the top of the page (**Getting started**, **Viewing
    data**, **Labeling**, and so on). Within each group, work through the pages in
    order the first time. Later you can jump straight to the feature you need using the
    search box at the top.

!!! note "A note on wording"
    Anything you click is written in **bold**, for example **File → Import…**. Keys you
    press are shown like ++ctrl+z++. Exact on-screen text is written in "quotation
    marks".
