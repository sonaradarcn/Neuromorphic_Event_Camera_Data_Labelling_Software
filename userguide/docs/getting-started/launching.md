# Launching the app

Once the software is [installed](installation.md), here is how to start it each time
you want to use it.

## The easy way (Windows)

Double-click **`app\run.bat`** in the main project folder, or run it from a terminal:

```bat
app\run.bat
```

This starts both halves of the app (the back end and the browser part) and then opens
your browser at **http://127.0.0.1:5173** automatically. `app\run.bat` finds the correct
Python environment for you.

Leave the black terminal window open while you work — closing it stops the app.

## The manual way (any operating system)

If you are not on Windows, or you prefer to start the parts yourself, open **two**
terminals.

**Terminal 1 — the back end:**

```bash
cd app/backend
python app.py
```

Wait until it says it is running on `127.0.0.1:5050`.

**Terminal 2 — the browser part:**

```bash
cd app/frontend
npm run dev
```

Then open **http://127.0.0.1:5173** in your browser yourself.

!!! note
    Make sure you have activated the conda environment (`conda activate
    eventcamera-blender`) in the terminal that runs the back end.

## Choosing a graphics card (first launch)

The very first time the app opens, it asks which graphics card to use for drawing the
point cloud. You are offered three choices:

- **Discrete** — a dedicated graphics card (fastest; choose this if you have one).
- **Integrated** — the graphics built into your processor (fine for smaller
  recordings).
- **Default** — let the system decide.

You can change this later under **Settings → General → GPU**. The bottom status bar
always shows the graphics card that is actually being used.

## Running on a remote server

If the recordings and the software live on a **different machine** (for example a lab
server), the simplest and safest way to reach the app is an **SSH tunnel**. On your own
computer, run:

```bash
ssh -L 5173:127.0.0.1:5173 user@your-server
```

Then open **http://127.0.0.1:5173** in your local browser. Everything runs on the
server; only the display comes to you.

!!! tip
    You only need to forward port **5173**. The browser part forwards its own requests
    to the back end on the server, so you do not need to expose port 5050.

Alternatively, on a trusted local network you can start the browser part with
`npm run dev -- --host 0.0.0.0` and open `http://<server-ip>:5173`. Do this **only** on
a network you trust, because there is no password protection.

---

The app is running. Next: [Quick start: your first labels](quick-start.md).
