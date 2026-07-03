# Changelog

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
