# Ranges & filters

The **Ranges & Filters** panel controls **which part of a recording is loaded and
shown**. Use it to focus on one time window, one region of the frame, or one polarity —
which also keeps large recordings fast. It lives in the right-hand panel.

<figure markdown="span">
  ![The Ranges & Filters panel with Time range, Spatial range, Polarity and Sample controls](../assets/17-ranges-filters.png){ .glb }
  <figcaption>The Ranges &amp; Filters panel in the right-hand panel.</figcaption>
</figure>

## What you can filter

| Control | What it limits |
| --- | --- |
| **Time range** (Start / End) | Only events between these two timestamps are loaded. |
| **Spatial range** (X / Y) | Only events inside this rectangle of the frame are loaded. |
| **Polarity** (All / ON / OFF) | Show all events, only brightening (ON) events, or only darkening (OFF) events. |
| **Sample** | A cap on how many points are loaded, for a lighter, faster preview. |

## Applying your changes

Changing a value does **not** update the view straight away. Your changes are held as
pending until you load them.

1. Set the values you want in the panel.
2. Notice the **"Pending changes not loaded yet"** badge — this reminds you the view is
   still showing the old window.
3. Click **Load** (or press ++ctrl+s++). The visible window reloads with your filters
   applied and the badge clears.

!!! tip "Use filters to speed up large recordings"
    On a recording with tens of millions of events, load a **short time window** or a
    smaller **Sample** value first. You can work on that window, then move the range
    along. See [Troubleshooting](../reference/troubleshooting.md#a-large-recording-is-very-slow-to-open).

### Resetting

Click **Reset** to restore the ranges to their defaults (the full recording). Remember
to click **Load** afterwards to apply the reset.

## Selecting everything inside the ranges

The ranges are also handy for **selecting** events, not just showing them.

- Press ++f++ (or use **Select by Range** on the toolbar) to select every event that
  falls inside the current ranges. You can then assign them all to a label at once.

## Painting a whole range

To label everything in the current range in one action, use **Paint Range**:

1. Set the ranges you want to cover.
2. Open the **Edit** menu and click **Paint Range** (also available on the toolbar).
3. Every event inside the range is assigned to the active label.

!!! note "Clearing by filter"
    Press ++e++ to **clear the labels** of events inside the current filter — the
    opposite of painting a range.

## Related pages

- [Selection tools](selection.md) — box, circle and lasso.
- [Managing labels](labels.md) — creating labels and assigning selections.
- [Moving through time](../viewing/time.md) — the playback bar and time scroll.
