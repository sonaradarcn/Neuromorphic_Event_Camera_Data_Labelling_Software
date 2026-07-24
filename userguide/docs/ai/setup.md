# Setting it up

Before you can use the [AI mode](overview.md), you need to install two extra pieces and
switch it on. You only have to do this once. This whole page is optional — skip it if
you are not using the AI assistant.

<figure markdown="span">
  ![Settings → MCP showing install status, the install guide and the Allow MCP toggle](../assets/29-settings-mcp.png){ .glb }
  <figcaption>Settings → MCP shows the install status, an install guide and the Allow MCP switch.</figcaption>
</figure>

## Step 1 — Install the extra Python packages

The AI mode needs two Python packages that are **not** part of the standard install.
In a terminal with the project's conda environment active, run:

```bash
pip install pillow "mcp[cli]"
```

!!! note
    If you already did this during [installation](../getting-started/installation.md),
    you can skip this step.

## Step 2 — Open Settings → MCP

1. On the menu bar, click **Settings**. The Settings window opens.
2. Choose the **MCP** section.

The panel shows the current **install status**, with two checks:

- **".mcp.json registered"** — the AI assistant knows how to reach the app.
- **"mcp Python package installed"** — the package from Step 1 is present.

## Step 3 — Register it with your AI assistant

If the status is not yet complete, the panel offers an **Install guide** — a ready-made
prompt you hand to your AI coding assistant:

> *"Paste this prompt into Claude Code and it will install and register the MCP
> automatically."*

1. Click **Copy** to copy the prompt.
2. Paste it into your AI coding assistant (for example Claude Code).
3. Let the assistant run — it installs and registers the MCP for you.
4. **Restart your AI assistant** so it picks up the new registration.

## Step 4 — Allow the AI to operate

Even once installed, the AI does nothing until you allow it:

1. Back in **Settings → MCP**, turn on **"Allow MCP to operate"**.

!!! warning "The safety switch"
    When **"Allow MCP to operate"** is **off**, *"all MCP annotation operations are
    rejected."* Leave it off whenever you are not actively running an AI session. You
    can turn it off at any moment to stop the assistant.

## You are ready

With the packages installed, the MCP registered and **"Allow MCP to operate"** switched
on, you can run a session. See
[Running an AI labelling session](using.md).
