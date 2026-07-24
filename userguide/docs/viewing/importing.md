# Importing a recording

Before you can label anything, you need to bring a recording into Event Label Studio.
This is called **importing**. You do it once per recording; afterwards the recording
becomes a **project** that you can reopen at any time.

!!! note "Where recordings live"
    Event Label Studio reads `.es` recordings from the
    `event_camera_get_started/recordings/` folder inside the project. If your recording
    is not there yet, see [Requirements & installation](../getting-started/installation.md#step-5-add-your-recordings).

## Import a recording

1. Click **File → Import…** in the menu bar. → A file picker opens.

    <figure markdown="span">
      ![The File menu open with Import highlighted](../assets/02-menu-file.png){ .glb }
      <figcaption>The <strong>File</strong> menu. Start every import here.</figcaption>
    </figure>

2. Choose the `.es` recording you want and confirm. → A **Name project** dialog
   appears.
3. Type a name for the project, then confirm.

<figure markdown="span">
  ![The Name project dialog](../assets/05-name-project-dialog.png){ .glb }
  <figcaption>The <strong>Name project</strong> dialog. The name identifies this project in the app.</figcaption>
</figure>

## How names and projects work

The name you type does more than label the project — it decides whether you are
creating a new project or opening an existing one.

| What you type | What happens |
| --- | --- |
| A **new** name | A fresh, independent project is created. |
| The **same** recording under a **different** name | A **separate** project is created, with its own labels. |
| A name that **already exists** | The existing project is **opened instead** of re-imported. |

!!! tip "Two labelling attempts, one recording"
    Because the same recording under a different name makes a separate project, you can
    keep two independent labelling attempts of the same data side by side.

When you type a name that is already taken, the app tells you plainly:

> A project with this name already exists — it will be opened instead of re-imported.

## New projects start empty

A newly imported project has **no preset labels** — the label schema is empty. You
create your first class yourself in the **Labels** section of the left panel. See
[Managing labels](../labelling/labels.md).

## What you see while it loads

Opening a recording takes a moment, especially for large ones. The app shows a series
of short progress messages so you know it is working:

- *"Opening dataset"*
- *"Loading points"*
- *"Starting backend cache task"*
- *"Building GPU buffers"*
- *"Cache ready"*

The **elapsed time** is shown alongside. When it finishes, your recording appears in the
3D view.

!!! warning "Large recordings are slower"
    Recordings up to roughly **20 million events** stay comfortably interactive. Much
    larger recordings will still open, but loading and moving around them is slower.

## Reopening a project later

You do not import a recording twice. To return to a project you already made, use the
**Recent Projects** submenu.

1. Click **File → Recent Projects**. → A submenu lists every project the app can find.

    <figure markdown="span">
      ![The Recent Projects submenu](../assets/03-menu-recent.png){ .glb }
      <figcaption>The <strong>Recent Projects</strong> submenu lists your openable projects.</figcaption>
    </figure>

2. Click the project you want. → It opens straight away.

If you have not made any projects yet, the submenu simply shows **(empty)**. You can
tidy the list with **Clear Recent Projects**.

!!! note "Managing projects in depth"
    To rename, export, reveal in a folder or delete a project, use the **Project
    Manager** (**File → Project Manager…**). See
    [The Project Manager](../projects/manager.md).

---

Next: [3D and XY views](views.md).
