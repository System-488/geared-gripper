# Geared gripper

A two-jaw gripper for micro:bit robots. Two printed gear arms mesh, so when the motor turns one the other turns the opposite way and the jaws close together. The jaws pin onto the arms, so you can swap them for what you want to pick up.

![Every piece of the family, at the same scale](views/family.png)

The gripper is a family of pieces that combine: a frame for your motor, a mount for your robot, a caster post that sets the height, and a pair of jaws. Each robot's combination is its own item:

| Item | Motor | Robot | Status |
|---|---|---|---|
| [Two-plate robot gripper](parts/two-plate-gripper/) | 9 g servo | Two 11 × 19 plates, 3 units apart, on Nezha motors | Proven |
| [Cutebot Pro gripper](parts/cutebot-pro-gripper/) | 9 g servo | Cutebot Pro | Draft |
| [Nezha motor gripper](parts/nezha-motor-gripper/) | Nezha motor | None yet | Draft |
| [Standard servo gripper](parts/standard-servo-gripper/) | Standard servo | Pin it on | Draft |
| [Gripper jaws](parts/gripper-jaws/) | Any | Any | Draft |

The [servo tilt-pan head](parts/tilt-pan-9g/) for a small camera is here too, because it is made from the 9 g gripper's frame and gear arms.

Every pair of jaws fits every frame's gear arms.

See them in 3D at [system-488.github.io/geared-gripper](https://system-488.github.io/geared-gripper/).

## Using this package

Each item's `stl/` folder has its prints, already turned the way they go on the printer. Its `README.md` says what to print and how to put it together.

To change a part, change its OpenSCAD source and run `s488 render`. `s488 pages --serve` shows each item's page, with its 3D view. See [AGENTS.md](AGENTS.md).

## Licence

The parts are dedicated to the public domain under CC0 1.0. Two libraries in `lib/` have their own licences: [Technic.scad](lib/Technic.scad/LICENSE) (MIT) and the [EV3 ball caster model](lib/models/ev3_ball_caster/LICENSE.txt) (CC BY-SA, by SquareD).

This package was moved from [League-Robotics/cad-cam-models](https://github.com/League-Robotics/cad-cam-models/tree/main/gripper) on 15 December 2026.
