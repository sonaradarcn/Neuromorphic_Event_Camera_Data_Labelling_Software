# FAQ

Short answers to common questions. If yours is not here, try
[Troubleshooting](troubleshooting.md).

## Can I import the same recording twice?

Yes. When you import, a **"Name project"** dialog asks for a name. Importing the **same
recording under a different name** creates an independent project, so you can keep
separate sets of labels for the same recording. If you reuse a name that already exists,
the app tells you *"A project with this name already exists — it will be opened instead
of re-imported."*

## Do new projects come with labels?

No. New projects start with **no preset labels** — an empty schema. You create your own
label classes with the **"New label…"** box. See
[Managing labels](../labelling/labels.md).

## Why can't I colour events by time?

In this build you cannot. Unlabelled events are coloured by **polarity** only (ON in
one colour, OFF in another). There is no control to colour them by timestamp. See
[Colours, point size &amp; panels](../viewing/display.md) for the colour options that do
exist.

## Is my data uploaded anywhere?

No. Everything runs **locally** on your own machine — the browser part, the back end and
(if you use it) the AI assistant. Nothing is uploaded to any server.

## Can other people use it over the network?

Only through a **trusted connection**. The app has **no login or password**, so the safe
way to reach it from another machine is an **SSH tunnel**
(`ssh -L 5173:127.0.0.1:5173 user@server`). See
[Launching the app](../getting-started/launching.md#running-on-a-remote-server). Only
expose it on networks you trust.

## How do I undo an AI edit?

Press ++ctrl+z++. Edits made by the [AI assistant](../ai/overview.md) go onto the **same
undo history** as your own, so you can reverse them exactly like manual changes.

## What formats can I export?

Three: **.npz** (labels), **.ply** (point cloud) and **.csv** (table). You can export
several at once. See [Exporting labels & data](../projects/export.md).

## Why did the wand select the whole scene?

Because the recording is **dense**, or the **camera is moving**. In those cases events
fill the frame and the [magic wand](../labelling/wand.md) joins everything into one
selection. This is expected — switch to the **lasso** or **box** tool, which
work at any density.

## How many events can it handle?

The interface stays smooth up to roughly **20 million events**. Larger recordings still
open — they simply take longer to load and transfer to the browser. The back end itself
can handle around **167 million events**. Use [Ranges & filters](../labelling/filters.md)
to load a smaller window and keep things fast.

## Why won't the AI assistant label my recording?

If it **declines**, the recording is probably **dense** or filmed with a **moving
camera**, so its geometry stage cannot separate the objects. That is deliberate — it
would rather stop than guess. Label those recordings by hand. See
[When to use it (and when not to)](../ai/when-to-use.md).

## Do I have to restart after changing something?

Only for **back-end** changes — the Flask back end does not reload on its own, so
restart it (close and re-run `app\run.bat`, or restart `python app.py`). The browser part
refreshes by itself.

## What does the ++ctrl+s++ shortcut do?

It is **Load** — it applies the current [Ranges & Filters](../labelling/filters.md) and
refreshes the visible window. It does **not** save a file; saving is done through
[Export Labels…](../projects/export.md).

---

Still have a question? See [Troubleshooting](troubleshooting.md) or open an issue on
[GitHub](https://github.com/sonaradarcn/Event-Label-Studio).
