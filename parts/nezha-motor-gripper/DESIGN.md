# Nezha motor gripper: design

## What it is for

The geared gripper for robots that drive it with a Nezha motor (the motor's own position control) rather than a servo. It attaches to the motor and stands on the Cutebot Pro gripper's caster post and caster. It has no mount to a robot yet.

## Measurements it depends on

| What | Value | From |
|---|---|---|
| The original frame | `lib/models/nezha_frame.stl` | Designed by hand in Part Designer and exported as a mesh |
| Nezha motor | `lib/models/nezha_motor.stl` | Stand-in, centred on its box (its shaft is not yet a datum) |
| Arm layer | 7.6 mm thick, 0.2 mm above the front wall | The 9 g frame's arm layer, so the same jaws and post fit |

Coordinates (`src/nezha.scad`): placed with the arm layer on the Cutebot Pro gripper's (z 19.22 to 26.82) and the axles at the same y (−22.3), so the Cutebot post and caster sit exactly where they do on the Cutebot.

## Constraints and changes to the original frame (10 December 2026)

- A land 2.1 mm proud and 4 units wide, centred on the jaws, so the post's back face sits at the gear teeth's reach plus 1 mm, as on the 9 g frame.
- Two blind pin holes, 8 mm deep and 16 mm apart, centred on the jaws, for the post's pins. The frame's hole columns are half a unit off the jaws' centre, so the old front-edge holes were 4.1 mm off.
- The old front-edge holes, and the cross holes the new ones would break into, filled.
- One cross hole drilled clean: the original had a ledge in it.

## How the files are made

`src/nezha.scad` makes the frame (from the original mesh, with the changes above) and shows the set in place. The arms are `lib/gripper/jaws.scad` (`nub_print`, side −1 for the driven arm, +1 for the idler). The post is the Cutebot Pro gripper's. `s488 render nezha-motor-gripper` exports them.

Checks in `src/nezha.scad` (`part =`): `clash` (the cube and ball jaws clear from closed to 60°), `arm_clash`, `hole_wall`, `pin_fit`, `caster_fit`.

## History and prompts

The prompts were not recorded. The original Nezha gripper (one frame, one-piece arms) is in `cad-cam-models/archive/grippers/scad/nezha_gripper.scad`. The front was redone on 10 December 2026, tried and approved the same day, and moved into this package on 15 December 2026 (the prints re-exported and checked: same volume and triangle count).

## Open

- **A mount.** The frame's back-plate holes are half a unit (4 mm) to the side of the 9 g frame's and 1.1 mm lower, so neither the two-plate block nor the Cutebot tab fits. Which robot it goes on decides the mount. See `views/mount_holes.png`.
- Print the redone frame and check the post's fit.
