# Changelog

## v1.0.0

First stable release. The tool is complete for its intended workflow: load an event
recording, label it per event by hand or with the acceleration tools, and export the
result for training.

- **Project layout** — the whole application now lives in a single `app/` folder: front
  end, back end, conda environment and launchers together. This replaces the earlier
  `prototype/` folder, whose name is retired; the launchers, the MCP configuration, the
  README and the user guide were all updated to match.
- **A launcher per platform** — `app/run-windows.bat`, `app/run-macos.command` and
  `app/run-linux.sh`. Each resolves the project's conda environment, frees a stale
  back-end port, installs front-end dependencies on first run, opens the browser, and
  stops the back end when the dev server exits or the window is closed. The shell
  scripts ship executable with pinned line endings, so they run straight after a clone.
- **User guide** — a full step-by-step guide with screenshots is published at
  <https://sonaradarcn.github.io/Event-Label-Studio/>, available in **10 languages**
  (the same set as the interface, with a machine-translation notice on the
  AI-translated ones). **Settings → About → Documentation** now opens it.

## v0.2.1

- **Internationalisation** — the UI now ships **10 languages**. English is split
  into **US / UK**, Chinese into **Simplified / Traditional**, and **French,
  German, Japanese, Korean, Hindi, and Arabic** are added (Arabic renders
  right-to-left). Languages other than English and Chinese are machine-translated
  and show a notice to that effect under Settings → Language. Any missing key
  falls back to English.
- **GPU display fix** — the status bar and Settings now show the GPU **actually
  in use**, read live from the render context and refreshed when it changes.
  Unplugging an external GPU (eGPU) now correctly reflects the fallback to the
  integrated GPU instead of showing a stale name.

## v0.2.0

- **AI-assisted auto-annotation via MCP** (new). An optional local
  [Model Context Protocol](https://modelcontextprotocol.io) server lets an AI
  agent (e.g. Claude Code) help annotate a recording:
  - **Calibration-first**: it learns your labeling preferences from *your own*
    labels (object size/duration priors + per-class visual exemplars), then
    proposes objects as temporal *tracklets* and only labels the ones that match
    your examples. Validated on labeled data at ~0.99 event-level precision/recall.
  - **Completion**: fills in the events your manual pass missed around objects
    you already labeled.
  - **Safe by construction**: it can only touch the project **currently open in
    the app**; every label write goes through the app's own **undo/redo** stack
    and the view **auto-syncs**; a live **MCP status** chip sits in the status bar
    (click it for the recent-operations log).
  - **Settings → MCP** to enable/disable it, see install status, and copy a
    one-click install prompt.
- Status bar: MCP status on the left, the activity text moved to the right.

## v0.1.2

- **Projects**: name each project on import — the same recording can be imported
  as several independent projects. New projects start with no preset labels.
- **Project Manager** (Settings → renamed from "Cache"): rename projects; the
  original file path is no longer shown. New entry under File → Project Manager.
- **Recent Projects** now auto-scans the cache, so any project shows up there.
- Terminology: "Open" → **Import**, "Recent" → **Recent Projects**.
- **Screenshot** (copies the current 3D / XY view to the clipboard) and **Print**
  (transparent background, page-orientation prompt; axes & labels printed as
  crisp vector SVG in the PDF) in the File menu.
- **Select All** (Ctrl+A) and **Esc** to deselect; the point-size setting is now
  remembered across sessions.
- **Collapsible** left / right panels.
- Removed the Import / Export buttons from the toolbar (still in the File menu).

## v0.1.1

- Added an animated startup splash screen (theme-adaptive, light/dark).
- Redesigned the **Settings → About** page.
- Removed the experimental desktop (pywebview) build — the app runs in the browser.
- Fixed the Windows launcher (`run.bat`) to reliably use the project's conda environment.

## v0.1.0

- Initial release: event-camera `.es` loading, 3D / XY views, selection tools
  (pan / box / circle / lasso / wand), ranges & filters, label management,
  Time Scroll, semi-automatic propagation tracking, video & data export,
  FPS readout, English/Chinese UI, and light/dark themes.
