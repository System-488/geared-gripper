# Servo tilt-pan head: design

A tilt table and a pan head for a small camera, each driven by a 9 g servo.

## Measurements, constraints and history

These are the notes the designer kept at the top of the source, as written. They quote what was asked for.

`src/tilt9g.scad`:

```text
Tilt table on the 9 g servo: the 9 g gripper frame of servo_gripper.scad
with a second bearing under the servo. Leave the gripper's idler arm out
and the spline nub can swing over the servo, through 90 deg from closed,
until the back face of its stub lies parallel to the frame's LEGO wall.
A second idler nub, turned over, runs on a LEGO 3L axle in a new arm layer
under the servo, on the spline axis and with its stub lined up with the
spline nub's. A plate pinned across the back faces of both stubs is then a
table carried on both sides of the servo, tilting about the spline axis.

Under the servo the frame grows three LEGO units: plate, arm layer, plate.
Both plates take the top plate's grid of pin holes; the hole on the spline
axis is the bottom arm's bearing. The arm layers are 6 studs apart, so the
pins in the two stubs sit on the LEGO grid. The top is unchanged, so the
frame still works as the gripper. As in the 9 g gripper, the frame holds
the bottom axle still in cross holes (P1 and P2) and the nub (the idler
arm, arms/right_arm) turns on it in its plain round hole (2026-10-31).

The table is a 3 x 7 plate of pin holes (rows 2 studs apart on the stubs'
pins, columns across both stubs), pinned to the stubs at its corners.
pan9g.scad's pan head pins to its middle 3 x 3, the pan axis through the
centre hole: tilt first, then pan.

Servo coordinates as servo_gripper.scad: Y up the output shaft (servo
bottom at y = 0), X across (LEGO wall at +X), Z along the servo. theta is
the spline arm's angle as in the gripper: 0 closed, -90 the table flat.

Assembly: the bottom closes the frame, so the servo can no longer come up
from below. Push the spline arm in sideways as for the gripper. The gap
over P1 lets the servo slide in from the front (-X) with its spline under
the arm; lift it onto the spline and screw up through the tab slots, by
way of the access holes in both bottom plates. Then slide the bottom nub
in and push the 3L axle up through P2, the nub and P1.
```

`src/pan9g.scad`:

```text
Pan head on the 9 g servo, for a camera on the tilt table (tilt9g.scad):
tilt first, then pan. The servo hangs upside down. Its spline presses into
a 3 x 3 spline plate that pins flat to the tilt table, and its body sits in
the pan frame, an L: a top over the servo's bottom end (a 4 x 5 grid of
pin holes for the camera) and one side down the servo's length (4 x 5). The servo turns its own body, frame and
camera about the spline, against the plate.

No tube and recess here (the gripper arms' conical bearing). The spline is
a press fit in the plate's round 4.65 socket, bottoms on a shelf, and the
horn screw comes down through the shelf into the spline from the plate's
table face, its head in a counterbore. The table's centre hole is over it.

Servo coordinates as servo_gripper.scad: Y up the output shaft (servo
bottom at y = 0), X across, Z along the servo, spline at z = spline_axis.
Mounted, Y points into the table. phi is the pan angle.

Pan frame (2026-10-31, the user's L): the top is 4 holes across (x = +-4,
+-12) and 5 along (z = 0, +-8, +-16), centred on the servo body (the spline,
and so the pan axis, is 5.4 off the middle column toward the wire end). The
side (+X) is one unit thick, 4 rows down from the top by 5 along, all blind
8 deep. The corner row is shared, so its holes alternate along the edge:
top, side, top, side, top. Under each tab only a leg the tab's width, with
the screw's pilot hole, down to the top. The -X side is open: the wire
(out of the case's end at y 4.0..5.6, under the -Z tab) turns in a groove
in the -Z leg's inner face and leaves that way. A top hole lies wholly over
the servo or the open side (through) or wholly under a leg or the side
(8 deep, blind).
The tabs sit on the legs, screwed down into them. Prints on the side's
face, so everything stands up off it.

Assembly: drop the servo in with its wire out the open side, screw down
through the tabs. Press the spline plate onto the spline, screw down
through the shelf into the spline (the 9 g kit's short horn screw), then
pin the plate to the table with 2L pins.
```

## How the files are made

Every STL is exported from the source with the settings in the `model` blocks of `system488.yaml`:

```bash
uv run https://system488.org/tools/render.py parts/tilt-pan-9g
```

## Prompts

The prompts were not saved separately. What was asked for is in the notes above.

Moved here from [League-Robotics/cad-cam-models](https://github.com/League-Robotics/cad-cam-models) on 23 December 2026.
