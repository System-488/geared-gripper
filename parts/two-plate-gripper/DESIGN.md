# Two-plate robot gripper: design

## What it is for

A gripper on the front of the League's two-plate Nezha robot: two 11 × 19 plates (the bought panel plate's shape, pin holes in every cell), 3 units apart, with the Nezha motors between them along the length and the wheels out the sides. The reflectance sensor stands on the bottom plate (its sensors down through pockets in it) or hangs under it. The front three rows between the plates are free, and that is where the mount goes.

It attaches to: the top plate's front three rows (10 pins down from the block), the top or bottom plate's front-edge holes (3 pins from the frame's wall), and the floor, through the caster.

## Measurements it depends on

| What | Value | From |
|---|---|---|
| Grid unit | 8 mm | The standard |
| Plates' spacing | 3 units: bottom plate z 0–8, motors 8–32, top plate 32–40 | The robot |
| Bottom plate's underside over the ground, on the wheels | 24.5 mm (`deck_h`) | Measured |
| EV3 caster, beam top to the ball's bottom | 28 mm (`caster_h`) | Measured; the model is 29.3 mm |
| 9 g servo | Case, tabs, spline: `servo_model()` in `lib/gripper/servo_frame.scad` | Calipers; the downloaded `servo_9g.stl` had its heights wrong |
| Gears | 24 teeth, module 1, axles 24 mm apart | Same as the 24-tooth gear on the grid |

Coordinates (`src/two_plate.scad`): x across the robot, y back from the plates' front edge, z up from the bottom of the bottom plate.

## Constraints

- Three flat prints, pinned with 2-unit friction pins and glued. One-piece grippers needed supports or odd angles and printed badly (review of 28 October 2026), so the gripper was split.
- One frame print for every 9 g robot: the same file as the Cutebot Pro gripper's. Each robot gets its own mount, and each height its own caster post.
- The frame's hole grid is centred on the gears' mesh, so the jaws sit on the plates' centre column with the axles at x = ±12.
- The frame's back wall is a full unit thick with 4 rows × 6 columns of holes. The block's two rows of front holes are 8 mm apart, so the heights come in steps of a wall row (8 mm).
- The caster post is as shallow as its holes and the caster's housing allow (`post_depth_for` in `lib/gripper/caster_post.scad`), but at least 17 mm where the closed can jaws' ring ends need the room: 16.8, 17.0 and 17.55 mm for level, low and front.
- The can jaws' ring ends are trimmed 3.1 mm so the closed jaws clear the caster's beam. In the front stance the arm layer is under the beam, where the caster's housing flares, and they hit it whatever the post's depth: front is for cube jaws only.

## How the files are made

`src/two_plate.scad` makes the frame, block and posts. The gear arms are `lib/gripper/servo_frame.scad` (driven arm, `servo = "9g"`) and `lib/gripper/jaws.scad` (idler arm). `s488 render two-plate-gripper` exports the prints into `stl/` and each piece in place into `assembly/` (level stance, can jaws).

`src/two_plate.scad` also has checks. Set `part` to one of these: `clash` (what the arms hit, at `theta`), `arm_clash`, `fit` (the sensor against everything), `caster_fit` and `block_fit`. Each should render empty.

`src/frame_mount.scad` shows the frame pinned flush onto a plate's front edge by the three horizontal holes in its floor's back edge (added 11 December 2026).

## History and prompts

The prompts were not recorded. The dated notes in the sources are what remains:

- 28 October 2026: the 9 g frame re-centred on the gears' mesh, with a full-unit back wall and a 4th row of holes. The caster post was added as its own print.
- 29 October 2026: rebuilt from the Cutebot Pro gripper's pieces, so the two robots share one frame print. The one-piece prints, with their bars, bracket and breakaway tilt base, were dropped. The old stances (drops of 0, 4.15 and 15.4 mm) became 1, 9 and 17 mm, in steps of a wall row.
- 10 December 2026: moved into the gripper family (`cad-cam-models/gripper/`), unchanged. The earlier gripper projects are in `cad-cam-models/archive/grippers/`.
- 11 December 2026: holes added in the back edge of the floor, so the frame pins flush onto a plate's front edge.
- 11 December 2026: the Gripper robot photographed (`photos/`) with this gripper, the level stance and the can jaws.
- 15 December 2026: moved into this package. The prints were re-exported and match the earlier ones (same volume and triangle count).

## What did not work

- One-piece grippers: they needed supports or odd print angles.
- The can jaws in the front stance: they hit the caster's housing (see above).
