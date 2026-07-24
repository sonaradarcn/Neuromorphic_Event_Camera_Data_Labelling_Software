# 3D and XY views

Event Label Studio shows your recording in two ways: a **3D** point cloud you can rotate
freely, and a flat **XY** image that looks like a normal camera frame. You switch
between them at any time, and your labels stay exactly the same in both.

## Switching between 3D and XY

The **3D | XY** toggle is on the right-hand side of the **toolbar**.

<figure markdown="span">
  ![The toolbar in the 3D view](../assets/08-toolbar.png){ .glb }
  <figcaption>The toolbar in <strong>3D</strong>. The view toggle is on the right, next to the point-size slider.</figcaption>
</figure>

- Click **3D** to see the full point cloud with time as an axis.
- Click **XY** to see the flat image plane.

## The 3D view

In the 3D view, the recording is a cloud of points. Each point is one event, placed by
its horizontal position (x), vertical position (y) and **time** (t). Because time is an
axis, a moving object appears as a **streak** running through the cloud — which makes it
easy to see and select whole objects.

<figure markdown="span">
  ![A recording in the 3D view](../assets/06-project-3d.png){ .glb }
  <figcaption>The 3D view. Moving objects appear as diagonal streaks because time is one of the axes.</figcaption>
</figure>

To move around the cloud, use the **Pan** tool (the default) and your mouse:

| Action | How |
| --- | --- |
| **Orbit (rotate)** | Hold the left mouse button and drag. |
| **Pan (slide)** | Drag with the middle mouse button. |
| **Zoom** | Roll the mouse wheel. |

!!! tip "Lost your bearings?"
    Rotate slowly. It helps to orbit a little, then zoom, then orbit again, rather than
    spinning the cloud quickly.

## The XY view

The **XY** view flattens the cloud onto the image plane, so it looks like a picture from
the camera. Time is no longer an axis here; instead you move through time with the
**playback bar** along the bottom.

<figure markdown="span">
  ![A recording in the XY view with the playback bar](../assets/07-project-xy.png){ .glb }
  <figcaption>The XY view. It looks like a camera frame, with the playback bar underneath.</figcaption>
</figure>

The XY view is the best place to **play** the recording and to use the **Circle** tool
and [propagation tracking](../labelling/tracking.md). See
[Moving through time](time.md) for the playback controls.

## Orienting the XY image

If the recording appears rotated or mirrored, the **XY** toolbar has extra buttons to
fix it. These only change how the image is *displayed* — they do not alter your data or
your labels.

<figure markdown="span">
  ![The XY toolbar with Circle, Rotate, Flip Y and Flip X](../assets/08b-toolbar-xy.png){ .glb }
  <figcaption>The XY toolbar adds the <strong>Circle</strong> tool and the <strong>Rotate</strong>, <strong>Flip Y</strong> and <strong>Flip X</strong> controls.</figcaption>
</figure>

| Control | What it does |
| --- | --- |
| **Rotate** | Turns the image by **0°, 90°, 180°** or **270°**. |
| **Flip Y** | Mirrors the image top-to-bottom. |
| **Flip X** | Mirrors the image left-to-right. |

!!! note
    These orientation controls live only on the **XY** toolbar. Switch to XY first if
    you cannot see them.

---

Next: [Colours, point size & panels](display.md).
