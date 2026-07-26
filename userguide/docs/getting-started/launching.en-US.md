# Launching the app

Once the software is [installed](installation.md), here is how to start it each time
you want to use it.

## The easy way: the one-click launcher

The `app` folder contains one launcher per operating system. Pick yours:

=== "Windows"

    Double-click **`run-windows.bat`** inside the `app` folder, or run it from a
    terminal:

    ```bat
    cd app
    run-windows.bat
    ```

=== "macOS"

    Double-click **`run-macos.command`** in Finder, or run it from a terminal:

    ```bash
    cd app
    ./run-macos.command
    ```

    !!! note "The first time on macOS"
        If nothing happens when you double-click, the file may not be marked as
        runnable yet. Run `chmod +x run-macos.command` once. If you downloaded the
        project as a ZIP rather than cloning it, macOS may also refuse to open the
        file; right-click it and choose **Open** the first time to allow it.

=== "Linux"

    Run it from a terminal:

    ```bash
    cd app
    ./run-linux.sh
    ```

    !!! note "If it will not start"
        Run `chmod +x run-linux.sh` once to mark the file as runnable. On a machine
        with no desktop, the launcher cannot open a browser for you, so it prints the
        address instead — open it yourself.

Whichever launcher you use, it does the same three things: it starts both halves of the
app (the back end and the browser part), it opens your browser at
**http://127.0.0.1:5173**, and it finds the correct Python environment for you.

Leave the terminal window open while you work. Closing it, or pressing ++ctrl+c++,
stops the whole app.

## The manual way (any operating system)

If you prefer to start the two parts yourself, open **two** terminals.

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
