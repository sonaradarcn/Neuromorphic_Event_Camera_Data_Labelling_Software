<h1 align="center">Event Label Studio</h1>

<p align="center">Label event-camera recordings by painting a point cloud in space and time.</p>

<p align="center">
	<a href="#"><img src="https://img.shields.io/badge/version-v1.0.0-blue.svg"></a>
	<a href="#"><img src="https://img.shields.io/badge/python-3.10-3776AB.svg?logo=python&logoColor=white"></a>
	<a href="#"><img src="https://img.shields.io/badge/React-19-61DAFB.svg?logo=react&logoColor=white"></a>
	<a href="#"><img src="https://img.shields.io/badge/Three.js-r182-000000.svg?logo=three.js&logoColor=white"></a>
	<a href="#"><img src="https://img.shields.io/badge/Flask-backend-000000.svg?logo=flask&logoColor=white"></a>
	<a href="#"><img src="https://img.shields.io/badge/license-MIT-green.svg"></a>
	<a href="https://sonaradarcn.github.io/Event-Label-Studio/"><img src="https://img.shields.io/badge/docs-user%20guide-0b7285.svg"></a>
</p>

<p align="center">
	<img src="docs/images/11-ui-labelled.png" alt="Event Label Studio with one class painted over a recording" width="100%">
</p>

---

## Why this tool exists

An event camera has no frames. Every pixel fires independently the moment its brightness
changes, so a recording is a stream of events `(x, y, t, polarity)` rather than a sequence of
images. Flatten a few seconds of that stream into one picture and moving objects smear into
each other; two objects that pass through the same place at different moments become a single
unreadable blob.

Give the same events a third axis and the problem dissolves. Each object becomes its own tube
through `(x, y, t)`, and labelling becomes something you can actually do: **paint the points**.

<p align="center">
	<img src="docs/images/01-concept-point-cloud.png" alt="The same events flattened into the image plane, and as an (x, y, t) point cloud" width="100%">
</p>

Event Label Studio is built entirely around that idea. It opens an `.es` recording, renders it
as an interactive point cloud in the browser, and gives you selection tools that work in space
**and** time — plus optional accelerators for when a recording is well behaved enough to let a
machine do the first pass.

<p align="center">
	<img src="docs/images/10-ui-point-cloud.png" alt="A freshly opened recording as an interactive point cloud, before any labelling" width="100%">
</p>

Above: a traffic recording just after opening, with each vehicle drawn as a diagonal streak
through the time axis. Below the surface, that is all a label is — a class assigned to every
point of this cloud.

## How a labelling session goes

<p align="center">
	<img src="docs/images/02-labelling-workflow.png" alt="The end-to-end labelling workflow, from loading a recording to exporting the labels" width="100%">
</p>

Load a recording, define your classes, narrow the view with filters, then pick how you want to
label: by hand, or with one of the accelerators. Review, move to the next window, export.
Whatever route you take, every edit goes through the same write path and the same undo stack,
so a machine-made edit is exactly as reversible as one you made yourself.

## Labelling by hand

The manual tools are the whole workflow on their own. They assume nothing about how the events
are distributed, so they keep working on any recording.

<p align="center">
	<img src="docs/images/05-manual-toolkit.png" alt="The manual toolkit: selection tools, time navigation, filters and actions" width="100%">
</p>

* **Box, circle and lasso** — draw a region in the current view. Select-through extends the
  selection through the full depth of the cloud when you want the whole time tube, not just
  what faces the camera.
* **Time scroll** — sweep a window along the time axis and see the events inside it previewed
  as a frame, so you can find a moment by what it looks like.
* **Filters** — narrow the working set by time range, spatial range or polarity before you
  select anything.
* **Assign, clear, undo, redo** — a single class per event, a live per-class histogram, and a
  confirmation step for anything destructive.

<table>
<tr>
<td width="50%"><img src="docs/images/12-tool-box.png" alt="Box selection drawn over the 3D point cloud"></td>
<td width="50%"><img src="docs/images/13-tool-lasso.png" alt="Freehand lasso selection over the 3D point cloud"></td>
</tr>
<tr>
<td><img src="docs/images/14-tool-circle-brush.png" alt="Circle brush painting over a vehicle in the XY frame view"></td>
<td><img src="docs/images/15-time-scroll.png" alt="Time-scroll mode with the frame preview in the corner"></td>
</tr>
</table>

## Three optional accelerators

None of these is required, and each hands control straight back to the manual tools when its
assumptions stop holding.

### Magic wand — one click, one object

Click an event and the wand returns the whole object it belongs to. It bins events into voxels
in `(x, y, t)`, drops voxels too sparse to be anything but noise, and grows a connected
component out from the one you clicked. Dropping the sparse voxels is what stops a thin trail
of noise welding two separate objects into one blob.

Three knobs, each of which maps to something you can reason about: a spatial gap, a time gap,
and a noise floor.

<p align="center">
	<img src="docs/images/06-magic-wand.png" alt="The magic wand as a voxel connected-components search, in five stages" width="100%">
</p>

### Propagation — follow one target through time

Select a target once, then let propagation carry it forward or backward in 33 ms slices. Each
slice is searched only inside a small predicted region, and candidates are scored on how well
they match the target you seeded.

The important part is what it does when it is unsure. Rather than guess and silently switch to
the wrong object, it **pauses** and hands the competing candidates back to you: continue,
re-seed from a corrected selection, or cancel.

<p align="center">
	<img src="docs/images/07-propagation.png" alt="The propagation tracker: per-slice logic, the adopt-or-pause decision, and the pause triggers" width="100%">
</p>

<table>
<tr>
<td width="50%"><img src="docs/images/16-propagation-paused.png" alt="A propagation run paused, with the panel offering continue, re-seed or cancel"></td>
<td width="50%"><img src="docs/images/17-propagation-assigned.png" alt="The tracked span assigned to a class, shown in the 3D view"></td>
</tr>
</table>

### AI-assisted labelling over MCP

The tool exposes its own operations over the [Model Context Protocol](https://modelcontextprotocol.io),
so an external AI agent can drive the same back end a human uses. The design is
*calibration-first*: the agent starts from **your** labels rather than from nothing, deriving
its acceptance rules from them and using them as visual exemplars.

Geometry and judgement are kept apart. Connected components propose *where* the candidate
objects are, so the agent never has to invent coordinates; the agent only decides *what* each
candidate is, by comparing it against your exemplars.

<p align="center">
	<img src="docs/images/08-ai-pipeline.png" alt="The calibration-first AI pipeline: calibrate, propose, judge, densify, commit" width="100%">
</p>

Because it is an agent editing your project, three guarantees are enforced: it can only touch
the project currently open in your browser, every write goes through the same undo stack a
human edit uses, and the interface reloads and tells you what the agent is doing.

## Under the hood

<p align="center">
	<img src="docs/images/03-architecture.png" alt="System architecture: browser front end, Flask back end, and an optional AI agent" width="100%">
</p>

A browser front end owns interaction and rendering; a Python back end owns decoding, caching
and the compute-heavy selection algorithms; an optional AI agent reaches that same back-end API
over MCP.

| Layer | Stack |
|---|---|
| Front end | React 19 · TypeScript · Vite · Three.js · in-house i18n, theming and binary point-cloud protocol |
| Back end | Python 3.10 · Flask · NumPy · SciPy · `event_stream` decoding · imageio + ffmpeg for video |

The data representation is what makes the rest possible: event geometry is decoded once and
then treated as immutable, while labels live in a separate array of one integer per event. A
label edit rewrites only the entries that changed, never the recording.

<p align="center">
	<img src="docs/images/04-data-pipeline.png" alt="The data representation and conversion pipeline, from raw .es to machine-learning-ready exports" width="100%">
</p>

Recordings are served to the browser as fixed-duration chunks, and coarser subsamples are
pre-computed alongside them so a lighter overview can be drawn in place of the full-resolution
cloud.

## What you get out

* **`labels.npz`** — the full per-event label array, compressed and lossless.
* **`labels.csv`** — a flat table of events and labels for analysis or training.
* **`labelled.ply`** — a coloured point cloud for visualisation.
* **`project.json`** — the class schema and project state, reloadable in the tool.
* **MP4 / WebM video** — the labelled animation, with configurable colour mode, background,
  frame window and frame rate.

## Other things it does

* **3D and XY views** — an `(x, y, t)` cloud plus a top-down frame view with rotation,
  mirroring and frame-by-frame playback.
* **Per-axis stretch** — scale X, Y and T independently to pull a time tube apart.
* **Polarity colouring** — a configurable base colour for unlabelled events, with optional
  ON/OFF contrast shading.
* **Cache and project management** — reopen, export, reveal or delete previously opened
  recordings.
* **English and Chinese interface**, light and dark themes, keyboard shortcuts, and
  preferences persisted server-side so they follow you between browsers.

## Requirements

* Python 3.10 — the simplest route is the conda environment in `app/environment.yml`
* Node.js ≥ 18 with npm

## Quick start

```bash
# 1. Clone
git clone https://github.com/sonaradarcn/Event-Label-Studio.git && cd Event-Label-Studio

# 2. Create and activate the back-end environment
conda env create -f app/environment.yml
conda activate eventcamera-blender

# 3. Start the back end (http://127.0.0.1:5050)
python app/backend/app.py

# 4. Start the front end (dev mode, http://127.0.0.1:5173)
cd app/frontend
npm install
npm run dev
```

**Single window** — build the front end once and the back end will serve it:

```bash
cd app/frontend && npm run build   # outputs to dist/
python app/backend/app.py          # open http://127.0.0.1:5050
```

**One click** — each platform has a launcher in `app/` that starts both halves, opens your
browser, and shuts everything down when you stop it.

| Platform | Launcher | How to start it |
|---|---|---|
| Windows | `app\run-windows.bat` | Double-click it, or run it from a terminal. |
| macOS | `app/run-macos.command` | Double-click it in Finder, or `./run-macos.command`. |
| Linux | `app/run-linux.sh` | `./run-linux.sh` from a terminal. |

On macOS and Linux, if your copy lost the permission bit:
`chmod +x app/run-macos.command app/run-linux.sh`.

## Documentation

The full user guide, available in ten languages, is at
**<https://sonaradarcn.github.io/Event-Label-Studio/>** and its source lives in `userguide/`.

## Project structure

```
Event-Label-Studio/
├─ app/                        # the application (everything needed to run it)
│  ├─ frontend/                # React + Three.js front end
│  │  └─ src/{components, pointcloud, hooks, api, i18n}
│  ├─ backend/                 # Flask back end
│  │  ├─ app.py                # REST API + static hosting (port 5050)
│  │  ├─ cache_store.py        # decode cache, chunking and level of detail
│  │  ├─ labels.py             # label read/write and undo/redo
│  │  ├─ tracks.py             # propagation tracking
│  │  ├─ video_render.py       # video and single-frame rendering
│  │  └─ mcp_server/           # MCP server for AI-assisted labelling
│  ├─ environment.yml          # conda environment definition
│  ├─ run-windows.bat          # one-click launcher (Windows)
│  ├─ run-macos.command        # one-click launcher (macOS)
│  └─ run-linux.sh             # one-click launcher (Linux)
├─ docs/images/                # figures used in this README
├─ userguide/                  # user guide (Material for MkDocs, ten languages)
└─ README.md
```

## License

The software is released under the [MIT](LICENSE) license.

The figures in `docs/images/` are **not** covered by that license. They are taken from the
author's MSc dissertation and are watermarked accordingly; please do not reuse them without
permission.

## Acknowledgements

This project is an MSc dissertation for COMP66060 at the University of Manchester. Thanks to my
supervisor, Dr. Alex Marcireau, for his guidance on event-camera data labelling, and to the
teams behind the public neuromorphic datasets used while developing the tool.
