# Running an AI labelling session

This page walks through an actual AI-assisted session from start to finish. It assumes
you have already followed [Setting it up](setup.md) and that **"Allow MCP to operate"**
is switched on.

Remember the model: **your AI coding assistant** (for example Claude Code) runs
separately on the **same computer** and does the work; the app keeps the project open,
exposes it to the assistant, and shows you the status.

<figure markdown="span">
  ![The MCP status chip in the bottom-left corner](../assets/22-mcp-chip.png){ .glb }
  <figcaption>Watch the MCP status chip while the assistant works.</figcaption>
</figure>

## Step by step

1. **Open your project in the app and keep it open.** The assistant can only touch the
   project that is currently open, so leave it in the foreground.
2. **Label a few examples by hand first.** Pick a class and label several clear
   examples of it using the [wand](../labelling/wand.md) or
   [lasso](../labelling/selection.md). These examples are what the AI calibrates
   against — the more representative they are, the better its results.
3. **Ask your AI assistant to do the work.** In your AI coding assistant (running on the
   same machine), ask it to **calibrate and complete the labelling** for the open
   project.
4. **Watch it work.** The view **updates on its own** as the assistant labels. The
   **MCP status chip** in the bottom-left changes:
    - **"MCP working"** (amber) while it is labelling.
    - **"MCP idle"** (green) when it has finished.
5. **Check what it did.** Click the **status chip** to open the **Recent MCP
   operations** dialog, which lists what the assistant changed. Click **Refresh** to
   update the list.

## Undoing AI edits

Every edit the assistant makes goes onto the **same undo history** as your own work.

- Press ++ctrl+z++ to undo the most recent AI edit. Press it again to keep stepping
  back.

!!! tip
    Because AI edits are undoable, you can let the assistant have a go, review the
    result, and simply undo it if you do not like it. Nothing is permanent until you
    export.

## Stopping the assistant

To block the assistant at any moment:

1. Open **Settings → MCP**.
2. Turn **"Allow MCP to operate"** off.

While it is off, *all MCP annotation operations are rejected* — the assistant cannot
change anything, even though the project is still open.

!!! note "Not an error"
    If your assistant reports that MCP is disabled or the project is not open, that is a
    **safety guardrail**, not a fault. Open the project and switch
    **"Allow MCP to operate"** back on. See
    [Troubleshooting](../reference/troubleshooting.md#mcp-is-disabled-or-project-not-open-in-the-app).

## Related pages

- [What the AI mode does](overview.md) — how the calibration works.
- [When to use it (and when not to)](when-to-use.md) — pick the right recordings.
- [Setting it up](setup.md) — installation and the Allow MCP switch.
