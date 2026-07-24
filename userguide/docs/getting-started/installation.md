# Requirements & installation

This page explains what you need on your computer and how to install Event Label
Studio for the first time. You only have to do this once.

## What you need

| Item | Details |
| --- | --- |
| **Operating system** | Windows, macOS or Linux. Windows has a one-click launcher; other systems start the app with two commands. |
| **A web browser** | Google Chrome is recommended. The app runs inside the browser. |
| **Python 3.10** | Installed through a *conda* environment (explained below). |
| **Node.js 18 or newer** | Needed to run the part of the app you see in the browser. |
| **Your recordings** | One or more event-camera recordings in `.es` format. |

!!! info "What is conda?"
    *Conda* is a free tool that installs Python and all the extra pieces the software
    needs, without disturbing anything else on your computer. If you do not have it,
    install **Miniconda** from the official website first.

## Step 1 — Download the software

Download or clone the project from GitHub:

```bash
git clone https://github.com/sonaradarcn/Event-Label-Studio.git
cd Event-Label-Studio
```

If you were given a `.zip` file instead, unzip it and open the resulting folder in a
terminal.

## Step 2 — Create the Python environment

From inside the project folder, run:

```bash
conda env create -f environment.yml
conda activate eventcamera-blender
```

The first command reads the included `environment.yml` file and installs Python 3.10
together with every package the back end needs (Flask, NumPy, SciPy and others). It can
take a few minutes. The second command switches your terminal into that new
environment, which is now called **eventcamera-blender**.

## Step 3 — Install the browser part

```bash
cd prototype/frontend
npm install
cd ../..
```

This downloads the packages used by the interface. It also only needs to be done once.

## Step 4 (optional) — Enable the AI assistant

The AI-assisted labelling mode needs two extra Python packages that are **not** part of
`environment.yml`:

```bash
pip install pillow "mcp[cli]"
```

You can skip this now and do it later if you decide to try the AI mode. See
[Setting it up](../ai/setup.md) for the rest of the AI setup.

## Step 5 — Add your recordings

Put your `.es` recordings in this folder inside the project:

```
event_camera_get_started/recordings/
```

They will then appear when you import a recording in the app.

---

Installation is complete. Next: [Launching the app](launching.md).

!!! warning "No password protection"
    Event Label Studio has no login or password. Only run it on your own computer or a
    trusted network. If you need to reach it from another machine, use the SSH-tunnel
    method described in [Launching the app](launching.md#running-on-a-remote-server).
