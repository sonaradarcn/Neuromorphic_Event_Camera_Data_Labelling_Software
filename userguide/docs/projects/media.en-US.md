# Video, screenshot & print

As well as [exporting the data](export.md), Event Label Studio can produce **pictures
and video** of what you see on screen — useful for reports, slides and sharing results.
All three live on the **File** menu.

## Render a video

**Render Video…** turns the recording's playback into a **video file** you can keep and
share.

1. On the menu bar, click **File → Render Video…**. The Render Video dialog opens.
2. Choose your options and confirm. The app renders the playback to a video file.

<figure markdown="span">
  ![The Render Video dialog](../assets/24-render-video-dialog.png){ .glb }
  <figcaption>The Render Video dialog.</figcaption>
</figure>

## Take a screenshot

**Screenshot** captures the **current view** at high quality — better than a normal
screen grab, because it re-renders the view rather than copying the screen pixels.

1. On the menu bar, click **File → Screenshot**.
2. The view is re-rendered at high quality and the image is copied to your
   **clipboard**.
3. Switch to another program (a document, a chat, an image editor) and **paste**
   (++ctrl+v++).

!!! info "It goes to the clipboard, not a file"
    Screenshot does **not** save a file. The image waits on your clipboard until you
    paste it somewhere. If you need a file, paste it into an image editor and save from
    there.

## Print to PDF

**Print…** produces a clean, high-quality PDF of the current 3D or XY view.

1. On the menu bar, click **File → Print…**. The Print dialog opens.
2. Choose the page **orientation** — **Landscape** or **Portrait**.
3. Confirm to produce the PDF.

<figure markdown="span">
  ![The Print dialog with orientation options](../assets/25-print-dialog.png){ .glb }
  <figcaption>The Print dialog. The background is transparent in the output.</figcaption>
</figure>

!!! note "About the printed output"
    The dialog explains: *"Print the current 3D | XY view. Choose page orientation; the
    background will be transparent."* In the PDF, the **axes and labels are crisp vector
    SVG** (they stay sharp at any zoom), while the points are saved as a high-resolution
    image.

## Related pages

- [Exporting labels & data](export.md) — save the labels and point cloud as data files.
- [3D and XY views](../viewing/views.md) — set up the view before you capture it.
