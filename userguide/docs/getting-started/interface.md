# The interface at a glance

This page is a guided tour of the Event Label Studio window. Once a project is loaded,
the screen is divided into a handful of regions. Learn where each one lives here, then
follow the links for the full details.

<figure markdown="span">
  ![The full Event Label Studio window with a recording loaded](../assets/06-project-3d.png){ .glb }
  <figcaption>The whole window with a recording open. The regions below are arranged around the central view.</figcaption>
</figure>

## The menu bar

Along the very top of the window is the **menu bar** with **File**, **Edit** and
**Settings**.

<figure markdown="span">
  ![The File menu open](../assets/02-menu-file.png){ .glb }
  <figcaption>The <strong>File</strong> menu: Import, Recent Projects, Export Labels and more.</figcaption>
</figure>

- **File** — import a recording, open a **Recent Project**, manage projects, close the
  project, export labels, and produce video, screenshots or prints.
- **Edit** — **Undo**, **Redo**, **Select All**, **Clear Selected** and **Paint
  Range**.
- **Settings** — opens the Settings window (Display, General, Projects, MCP, Shortcuts
  and About).

<figure markdown="span">
  ![The Edit menu open](../assets/04-menu-edit.png){ .glb }
  <figcaption>The <strong>Edit</strong> menu holds the editing commands, each with a keyboard shortcut.</figcaption>
</figure>

See [Importing a recording](../viewing/importing.md) and the
[Settings reference](../settings/reference.md).

## The toolbar

Just below the menu bar sits the **toolbar**. This is where the selection tools and the
view controls live.

<figure markdown="span">
  ![The toolbar in the 3D view](../assets/08-toolbar.png){ .glb }
  <figcaption>The 3D toolbar: Pan, Box, Lasso, Wand, Time scroll, the 3D | XY view toggle and the point-size slider.</figcaption>
</figure>

It holds the **Pan**, **Box**, **Lasso** and **Wand** selection tools, the **Time
scroll** tool, the **3D | XY** view toggle and the **Point size** slider. In the **XY**
view it also shows a **Circle** tool and the **Rotate**, **Flip Y** and **Flip X**
buttons.

See [Selection tools](../labelling/selection.md) and
[3D and XY views](../viewing/views.md).

## The left panel

Down the left-hand side is the **left panel**. It has three sections.

<figure markdown="span">
  ![The left panel showing Dataset, Statistics and Labels](../assets/09-left-panel.png){ .glb }
  <figcaption>The left panel: <strong>Dataset</strong>, <strong>Statistics</strong> and <strong>Labels</strong>.</figcaption>
</figure>

- **Dataset** — information about the recording you have open.
- **Statistics** — the **Total** number of events and how many are **Unlabelled**.
- **Labels** — create classes, pick the active label, and assign or clear labels.

See [Managing labels](../labelling/labels.md).

## The main view

The large area in the middle is the **main view** — the interactive point cloud. This
is where you rotate, zoom and select. It shows either the **3D** cloud or the flat
**XY** image, depending on the view toggle on the toolbar.

<figure markdown="span">
  ![The XY view with the playback bar](../assets/07-project-xy.png){ .glb }
  <figcaption>The same recording in the flat <strong>XY</strong> view, with the playback bar underneath.</figcaption>
</figure>

See [3D and XY views](../viewing/views.md) and
[Colours, point size & panels](../viewing/display.md).

## The right panel

Down the right-hand side is the **right panel**.

<figure markdown="span">
  ![The right panel showing Inspector, Label Histogram and Ranges & Filters](../assets/10-right-panel.png){ .glb }
  <figcaption>The right panel: the <strong>Inspector</strong>, the <strong>Label Histogram</strong> and <strong>Ranges &amp; Filters</strong>.</figcaption>
</figure>

- **Inspector** — details about the current selection or point.
- **Label Histogram** — how many events carry each label.
- **Ranges & Filters** — limit which events are shown by time, position or polarity.

See [Ranges & filters](../labelling/filters.md).

!!! tip "Make more room"
    Both side panels can be folded away using the small **‹** and **›** buttons on the
    panel edges, giving the main view more space. See
    [Colours, point size & panels](../viewing/display.md).

## The playback bar

In the **XY** view, a **playback bar** appears along the bottom of the main view.

<figure markdown="span">
  ![The playback bar in the XY view](../assets/19-playback-bar.png){ .glb }
  <figcaption>The playback bar: play/pause, step controls, speed and the time window.</figcaption>
</figure>

Use it to play the recording forward in time, step frame by frame, and set the playback
speed and window. See [Moving through time](../viewing/time.md).

## The status bar

Along the very bottom of the window is the **status bar**.

<figure markdown="span">
  ![A close-up of the status bar](../assets/21-status-bar.png){ .glb }
  <figcaption>The status bar shows live information, including the graphics card in use.</figcaption>
</figure>

It shows the graphics card that is actually being used and other live messages. On the
far left, an **MCP** status chip appears when the optional AI assistant is set up.

---

Next: [Importing a recording](../viewing/importing.md).
