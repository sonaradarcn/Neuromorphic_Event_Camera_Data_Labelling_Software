# Troubleshooting

Common problems and how to fix them.

## The app won't open in the browser

- Check that **both** parts are running. With the launcher for your platform this
  is automatic; started
  manually, you need the back end (`python app.py`) **and** the browser part
  (`npm run dev`) running at the same time.
- Open **http://127.0.0.1:5173** (not 5050). Port 5050 is the back end and is not meant
  to be viewed directly.
- If the terminal that runs the launcher was closed, the app stops. Start it again.

## Nothing happens when I change a setting on the server side

The back end does **not** reload automatically. If you have changed back-end code or
configuration, stop and restart it (close and re-run the launcher, or restart
`python app.py`). The browser part, by contrast, refreshes on its own.

## A large recording is very slow to open

The interface stays smooth up to roughly **20 million events**. Larger recordings take
noticeably longer to load, because the data has to be built and transferred to the
browser. The recording will still open; it simply needs patience. Tips:

- Use **Ranges & Filters** to load only the time window you are working on. See
  [Ranges & filters](../labelling/filters.md).
- Reduce the **Sample** value to preview fewer points while you navigate.

## "MCP is disabled" or "project not open in the app"

These are **safety messages, not errors**. The AI assistant is only allowed to touch
the project that is currently open in the app, and only when the AI mode is switched on.
To resolve them:

- Open the project you want the AI to work on, and keep the app in the foreground.
- Turn on **Settings → MCP → "Allow MCP to operate"**.

See [Running an AI labelling session](../ai/using.md).

## The graphics card shown is wrong, or the display is on the wrong card

The status bar shows the card that is **actually** drawing the view. If you have an
external graphics card driving the display, the browser cannot fall back to the
built-in card while that display is connected — this is a limitation of the operating
system, not the app. You can pick a preferred card under **Settings → General → GPU**.

## The wand selects far too much (the whole scene)

On **dense** recordings, or when the camera itself is moving, events fill the frame and
the wand's region-growing joins everything together. This is expected. In these
situations, use the **box or lasso** tools instead (both work in the 3D view) — they work at any density.
See [The magic wand](../labelling/wand.md#when-the-wand-works-and-when-it-does-not).

## My labels disappeared / I made a mistake

Press ++ctrl+z++ to undo. This includes edits made by the AI assistant, which go onto
the same undo history. You can undo several steps in a row.

## Still stuck?

Open an issue on the project's GitHub page:
[github.com/sonaradarcn/Event-Label-Studio](https://github.com/sonaradarcn/Event-Label-Studio).
