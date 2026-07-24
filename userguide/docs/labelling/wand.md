# The magic wand

The **magic wand** is an optional shortcut. With one click it selects a whole
connected object — for example a moving car — instead of you having to draw around
it by hand. It is one of several accelerators layered on top of the always-available
[box, circle and lasso tools](selection.md); those manual tools still work everywhere,
and the wand simply saves time when the conditions suit it.

!!! info "Where the wand works"
    The wand only works in the **3D view**. If you are in the XY view, switch to 3D
    first (the **3D | XY** toggle on the right of the toolbar). Its keyboard shortcut
    is ++w++.

<figure markdown="span">
  ![The wand tool options bar showing Voxel size, Voxel time, Min/voxel and Apply](../assets/14-wand-options.png){ .glb }
  <figcaption>The wand's tool options bar appears at the top when the wand is active.</figcaption>
</figure>

## What it does

The wand looks at the point you click and grows outwards, gathering every nearby event
that belongs to the same object. Because events that make up one moving object sit close
together in space **and** time, the wand can follow the object's shape and stop at its
edges — all from a single click.

## How to use it

1. Make sure you are in the **3D view**.
2. On the toolbar, click **Wand** (or press ++w++). The tool options bar appears at the
   top of the view.
3. Move your mouse over an object in the point cloud and **click a point on it**. The
   whole connected object is selected and highlighted.
4. Assign the selection to a label as usual — click the label chip to make it active,
   then press ++enter++ (or click **Assign Selected**).

That is the whole workflow: click → the object is selected.

## Adding to and subtracting from a selection

You rarely need to start over if the wand grabs slightly too much or too little. Hold a
key while you click:

| Hold while clicking | Result |
| --- | --- |
| *(nothing)* | Replace the selection with the new object |
| ++shift++ | **Add** the clicked object to the current selection |
| ++ctrl++ (or ++cmd++ on Mac) | **Subtract** the clicked object from the selection |

!!! tip
    Use ++shift++-click to build up a selection across several objects, then label them
    all at once.

## The tool options bar

The options bar lets you tune how the wand decides what counts as "the same object".
The defaults suit most sparse recordings, so try a plain click first and only adjust
these if the result is not quite right.

| Option | Default | What it does |
| --- | --- | --- |
| **Voxel size** | 15 px | The largest spatial gap still treated as the same object. Smaller = finer separation; larger = bridges bigger gaps between parts of an object. |
| **Voxel time** | 100 ms | The time window used when joining events together. |
| **Min/voxel** | 2 | The minimum number of events in a small region for it to count. Higher = cleaner objects on dense recordings (it drops sparse noise that would otherwise bridge everything into one blob); 1 = the legacy behaviour. |

### The Apply button

After you change any of the values above, click **Apply** to re-run the wand on the
point you last clicked, using the new settings.

!!! warning "Changes are not applied automatically"
    Changing a value on its own does nothing until you click **Apply** or make a new
    click. A fresh click on a different point also uses the current parameters.

## When the wand works and when it does not { #when-the-wand-works-and-when-it-does-not }

The wand is brilliant in some recordings and unhelpful in others. Knowing the
difference saves a lot of frustration.

=== "Works brilliantly"

    On **sparse recordings from a static (fixed) camera**, each moving object is a
    tidy, separate cluster of events with empty space around it. One click on the
    object selects the whole thing. This is the wand at its best.

=== "Does not work"

    On **dense recordings**, or when the **camera itself is moving**, events fill the
    whole frame. The wand's region-growing then joins everything together and you end
    up selecting the entire scene. This is expected behaviour, not a bug.

!!! note "What to do on dense or moving-camera recordings"
    Switch to the **lasso** (++l++) or **box** (++b++) tool and
    select by hand. Those tools work at any density. See
    [Selection tools](selection.md).

If the wand keeps selecting far too much, see the matching entry in
[Troubleshooting](../reference/troubleshooting.md#the-wand-selects-far-too-much-the-whole-scene).
