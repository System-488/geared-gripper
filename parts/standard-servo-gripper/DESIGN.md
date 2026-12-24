# Standard servo gripper: design

## What it is for

The geared gripper for a standard-size hobby servo, where a 9 g servo is too weak. It pins onto a robot with pin holes through the frame's pin-hole face.

## Measurements it depends on

| What | Value | From |
|---|---|---|
| Standard servo | `lib/models/standard_servo.stl` | A downloaded model (see `bought/standard-servo`) |
| Gears | 24 teeth, module 1, axles 24 mm apart | The same arms as every frame |

## How the files are made

Everything is `lib/gripper/servo_frame.scad` with `servo = "standard"`. `src/standard.scad` only names the set. `s488 render standard-servo-gripper` exports the prints and the pieces in place. Check: `part = "clash"` (what the arms hit at `theta`; should be empty).

## History and prompts

The prompts were not recorded. This is the original servo frame (`scad/servo_gripper.scad` in `cad-cam-models`), moved into the gripper family on 10 December 2026 and into this package on 15 December 2026, unchanged (the prints re-exported and checked: same volume and triangle count).

## Open

- **A caster post.** The posts made for the 9 g frame don't fit this frame (10 December 2026: may be redone later).
