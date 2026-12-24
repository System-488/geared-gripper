# Cutebot Pro gripper: design

## What it is for

A gripper on the front of the ELECFREAKS Cutebot Pro, replacing a gripper improvised from a servo kit on a plate (28 October 2026). It attaches to the two bosses on the robot's nose (M3 threads, one grid unit either side of the centre line) and stands on its own EV3 ball caster.

## Measurements it depends on

| What | Value | From |
|---|---|---|
| Chassis underside at the front, over the ground, robot level | 18.6 mm (`front_h`) | Measured, 28 October 2026 |
| Chassis board thickness | 1.5 mm (`nose_t`) | Measured, 28 October 2026 |
| Bosses, proud of the board | 1.5 mm (`boss_h`) | Measured, 28 October 2026 |
| Bosses' centres behind the nose's tip | 13.5 mm (`boss_back`) | **A guess: measure it** |
| Bosses across | ±8 mm | One grid unit each side of the centre line |
| EV3 caster, beam top to the ball's bottom | 28 mm | Measured; the model is 29.3 mm |

Coordinates (`src/cutebot.scad`): x across (the jaws on x = 0), y back from the nose's tip (ahead is negative), z up from the ground.

## Constraints

- Three flat prints, pinned with 2-unit friction pins and glued, because the one-piece grippers needed supports or odd print angles.
- The frame is the same print as the two-plate robot's. Only the tab and the post are this robot's.
- The tab's five front pins pick a row of the frame's wall (`tab_row`), and that row sets the gripper's height in 8 mm steps. The top row puts the cube jaws 4.0 mm off the ground.
- The caster post holds the frame at that height. Its depth (17.0 mm) is set by the closed can jaws' ring ends, which are trimmed 3.1 mm to clear the caster's beam.

## How the files are made

`src/cutebot.scad` makes the tab and the post, and shows the whole gripper on the nose. The frame comes from `../two-plate-gripper/src/two_plate.scad` (`part = "print_frame"`): one print for both robots. `s488 render cutebot-pro-gripper` exports the prints and the pieces in place. `uv run parts/cutebot-pro-gripper/src/plate.py` lays the prints out on beds (`stl/cutebot_set*.stl`, pictures in `views/`).

Checks in `src/cutebot.scad` (`part =`): `clash`, `arm_clash`, `caster_fit`. Each should render empty.

## History and prompts

The prompts were not recorded. From the dated notes in the sources:

- 28 October 2026: first version, three flat prints, to replace the improvised gripper.
- 29 October 2026: the frame made the same print as the two-plate robot's; the can jaws' ring ends trimmed to close clear of the caster.
- 10 December 2026: moved into the gripper family, unchanged.
- December 2026: the bed layouts (`src/plate.py`). They include both gear arms, which an earlier bed layout (4 December 2026) lacked.
- 15 December 2026: moved into this package; the prints re-exported and checked against the earlier ones (same volume and triangle count).

## Open

- Measure `boss_back`.
- Photograph it printed on the robot, to call it proven. (A bed of these parts was laid out on 4 December 2026; whether that set was printed and fitted isn't recorded here.)
