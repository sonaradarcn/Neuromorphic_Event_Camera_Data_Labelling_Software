# Colours, point size & panels

This page covers how the point cloud is coloured, how to change the size of the points,
and how to fold the side panels away for more room. These settings only change how the
recording **looks** — they never change your data or your labels.

## Colour by polarity

Every event has a **polarity**: it is either an **ON** event (brightness went up) or an
**OFF** event (brightness went down). Event Label Studio colours **unlabelled** events
by their polarity so you can read the structure of the scene.

<figure markdown="span">
  ![The point cloud coloured by polarity](../assets/11-color-polarity.png){ .glb }
  <figcaption>Colour by polarity: <strong>ON</strong> events are orange, <strong>OFF</strong> events are blue.</figcaption>
</figure>

| Polarity | Colour |
| --- | --- |
| **ON** (brightness increased) | Orange |
| **OFF** (brightness decreased) | Blue |

Once you assign a label to events, they take on that **label's** colour instead of the
polarity colours.

!!! note "There is no colour-by-time option"
    In this build, unlabelled events are coloured by **polarity** only. There is no
    toggle to colour them by timestamp.

### Adjusting the polarity colours

Two settings control the polarity look. Open **Settings** from the menu bar and go to
the **Display** section.

- **Unlabelled colour** — a colour picker for unlabelled events.
- **Polarity contrast** — a slider that makes ON events brighter and OFF events darker,
  which helps you tell the two apart.

## Point size

If the points look too small and sparse, or too large and clumped, adjust the **Point
size** slider on the **toolbar**.

<figure markdown="span">
  ![The toolbar showing the point-size slider](../assets/08-toolbar.png){ .glb }
  <figcaption>The <strong>Point size</strong> slider lives on the right of the toolbar.</figcaption>
</figure>

- Drag the slider **left** for smaller points, **right** for larger points.
- The range runs from roughly **×0.2** to **×3.0**.

!!! tip "Your choice is remembered"
    The point size you set is **remembered across sessions**, so you do not have to set
    it again each time you open the app.

## Collapsing the side panels

To give the main view more room, you can fold away the left or right panel.

1. Find the small **‹** or **›** button on the inner edge of a panel.
2. Click it. → The panel folds away and the main view grows.
3. Click the same button again to bring the panel back.

<figure markdown="span">
  ![The left panel with its collapse button](../assets/09-left-panel.png){ .glb }
  <figcaption>The <strong>‹</strong> and <strong>›</strong> buttons on the panel edges fold the panels away.</figcaption>
</figure>

!!! note "Where each setting lives"
    - **Point size** is on the **toolbar**.
    - **Unlabelled colour** and **Polarity contrast** are in **Settings → Display**.
    - The **left panel** itself holds only **Dataset**, **Statistics** and **Labels** —
      there are no colour controls inside it.

---

Next: [Moving through time](time.md).
