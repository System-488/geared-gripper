# Gripper jaws: design

## What it is for

One set of jaws for every geared gripper frame, so a robot can change what it picks up without a new frame. The part that stays in the frame is the gear arm: a 24-tooth gear sector, a hub and a short stub. Only the jaw changes.

## Measurements and constraints

| What | Value | Why |
|---|---|---|
| Attachment | Two friction pins into the stub's inner face, axes pointing at the other jaw | Squeezing pushes the jaw onto its pins instead of off them |
| Arm layer | 1 grid unit (7.6 mm) thick near the hub | Everything near the hub stays in this layer; only the end, about 4 cm out, is taller |
| Can ring | 65 mm inside, for a 66 mm can | The original one-piece gripper's ring, now on a pinned base |
| Can ring's back ends | Cut flat 3.1 mm (`ring_trim`) with a 2 mm fillet | So the closed jaws clear the Cutebot Pro gripper's caster beam (29 October 2026) |
| Can ring angle | Turned 15° on the arm and 5° open about the axle | The tips meet on the centre line at 6.8°, the halves are concentric at 5°, and the tips lap fully at 4.3°, the closing limit |
| Cube paddles | 38 mm tall, 26 mm apart and parallel when closed | A 26 mm foam cube |
| Ball cup | 38 mm tall | A 40 mm ball, closed on it at 0° |

Each right jaw is its left jaw mirrored (x → −x) and flipped (z → layer thickness − z).

## How the files are made

`lib/gripper/jaws.scad`, shared with every frame: `part = "print"`, `arm` = `can`, `cube`, `cube_low`, `cube_short` or `ball`, `side` = −1 (left) or 1 (right). `s488 render gripper-jaws` exports all ten. The same file makes the gear arms (`part = "nub_print"`).

This item has no `src/` of its own: its source is in the package's `lib/`, because every frame's assembly draws the jaws in place too.

## History and prompts

The prompts were not recorded. The jaws were split from the one-piece ring arms of the first gripper (`cad-cam-models/archive/`) so they could be swapped, then the can ring was trimmed and turned on 29 October 2026. Moved into this package on 15 December 2026 and checked against the earlier exports (same volume and triangle count).
