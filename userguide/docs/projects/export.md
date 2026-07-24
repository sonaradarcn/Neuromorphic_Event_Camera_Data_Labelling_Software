# Exporting labels & data

When you have labelled a recording, **export** turns your work into files you can use
elsewhere — for example to train a machine-learning model or to open the point cloud in
another program.

<figure markdown="span">
  ![The Export Labels dialog with file-type checkboxes and sub-sample options](../assets/23-export-dialog.png){ .glb }
  <figcaption>The Export Labels dialog.</figcaption>
</figure>

## Opening the export dialog

On the menu bar, click **File → Export Labels…**. The Export Labels dialog appears.

!!! note "Use the menu"
    The ++ctrl+e++ shortcut is not wired up in this build. Open the export dialog from
    **File → Export Labels…** instead.

## Choosing what to save

Tick one or more file types. You can export several at once:

| Checkbox | File | Best for |
| --- | --- | --- |
| **.npz (labels)** | A NumPy archive of the events and their labels. | Training a model in Python. |
| **.ply (point cloud)** | A standard point-cloud file. | Viewing in other 3D software. |
| **.csv (table)** | A plain table, one row per event. | Spreadsheets and quick inspection. |

## Full data or a smaller preview

The **"Sub-sample the point cloud / table"** toggle decides how much data goes into the
file:

- **Off** — every event is exported. This is **lossless** (nothing is dropped) but the
  files can be large.
- **On** — a smaller, time-stratified **preview** is exported. Use the **Sample size**
  box to set how many points. This is handy for a quick look or a lightweight sample.

!!! info "How files are named"
    A sub-sampled export is marked with **`_preview`** in its filename, so you can tell
    a preview apart from a full export at a glance.

## Only the labelled events

Turn on **"Only labelled events"** to leave out every unlabelled event. This is ideal
for building a **training set**, where the background noise is not wanted.

## Before you save

The dialog shows a **summary** of the export set — how many events will be written and
the naming that will be used (a `_preview` name for a sub-sample, or the full name
otherwise). Check it, then confirm to save the files.

!!! warning "Nothing labelled yet?"
    If the project has no labels, the dialog **warns you** before exporting. Go back and
    label some events first, or the export will contain no useful labels.

## Related pages

- [The Project Manager](manager.md) — you can also **Export** from there.
- [Video, screenshot & print](media.md) — other ways to get output out of the app.
