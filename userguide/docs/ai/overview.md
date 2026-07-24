# What the AI mode does

Event Label Studio can hand some of the labelling work to an **AI assistant**. This is
completely **optional**. Everything the AI does, you can do by hand with the
[selection tools](../labelling/selection.md), the [magic wand](../labelling/wand.md)
and [propagation tracking](../labelling/tracking.md). The AI is simply a way to go
faster when a recording suits it.

<figure markdown="span">
  ![The MCP status chip in the bottom-left corner of the window](../assets/22-mcp-chip.png){ .glb }
  <figcaption>The MCP status chip (bottom-left) shows what the AI assistant is doing.</figcaption>
</figure>

## How it works, in plain English

The AI mode is **calibration-first**. That means it learns from **your own labels**
before it does anything, so its work looks like yours:

1. **It learns your rules.** From the examples you have already labelled, it works out
   the typical **size** and **duration** of each class, and it keeps a few **visual
   examples** of each class to compare against.
2. **It proposes objects.** It scans the recording and puts forward candidate objects
   (tracklets) that might belong to a class.
3. **It judges each one against your examples.** A candidate is only accepted if it
   looks like the examples you labelled. Anything that does not match is left alone.
4. **It labels densely.** For accepted objects it fills in all the matching events, not
   just a rough outline.
5. **Completion mode fills the gaps.** It can also tidy the boundary events around
   objects you already labelled by hand, so the edges are complete.

## Who actually runs it

This is the key thing to understand: **the app does not have a "run AI" button.**

The AI assistant is a **separate program you run yourself** — for example Claude Code —
on the same computer. The app opens a small local connection (an **MCP server**) and
shows its status; you point your AI assistant at the open project and ask it to do the
labelling. See [Setting it up](setup.md) and
[Running an AI labelling session](using.md).

## It is safe by design

!!! info "What the AI can and cannot touch"
    - It can only work on the **project currently open** in the app. It cannot reach any
      other project or any other file.
    - Every change it makes goes onto the **normal undo history** — press ++ctrl+z++ to
      reverse an AI edit, just like your own.
    - The view **updates live** as it works, so you can watch and stop it at any time.
    - You can block it entirely with a single switch (**Settings → MCP → "Allow MCP to
      operate"**).

## When it helps — and when it does not

The AI works best on **sparse recordings from a static camera**, where objects look
like the examples you labelled. On **dense** or **camera-motion** recordings it will
**decline** rather than guess. This is covered in detail in
[When to use it (and when not to)](when-to-use.md).

## Next steps

1. [Setting it up](setup.md) — install the extra pieces and enable it.
2. [Running an AI labelling session](using.md) — the step-by-step routine.
3. [When to use it (and when not to)](when-to-use.md) — pick the right recordings.
