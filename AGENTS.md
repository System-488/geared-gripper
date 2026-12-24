# Instructions for agents

This repository is a System 488 package: the geared gripper, its variants for different robots, and its swappable jaws. Read [reference/package-format.md](reference/package-format.md) for what a package is and what goes in `system488.yaml`.

## Layout

| Path | What |
|---|---|
| `system488.yaml` | The package manifest |
| `parts/<item>/` | One item each: `system488.yaml`, `view.yaml` (what its 3D view shows), `README.md` (the page), `DESIGN.md` (intent, measurements, what was tried), `src/`, `stl/` (prints), `assembly/` (each piece in place), `views/`, `photos/` |
| `bought/<item>/` | Stand-in models of bought parts the gripper is designed around |
| `lib/` | OpenSCAD shared by the items: `gripper/` (gears, gear arms and jaws, servo frames, caster post), `lego.scad` (pin holes and axle holes, from Technic.scad), measured `models/` |

## Items

| Item | Kind | What |
|---|---|---|
| [parts/two-plate-gripper](parts/two-plate-gripper/) | assembly | 9 g servo, on a robot of two 11 × 19 plates |
| [parts/cutebot-pro-gripper](parts/cutebot-pro-gripper/) | assembly | 9 g servo, on the Cutebot Pro's nose |
| [parts/nezha-motor-gripper](parts/nezha-motor-gripper/) | assembly | Nezha motor; no robot mount yet |
| [parts/standard-servo-gripper](parts/standard-servo-gripper/) | assembly | Standard servo; no caster post yet |
| [parts/tilt-pan-9g](parts/tilt-pan-9g/) | assembly | A camera head on two 9 g servos, made from the gripper's frame and arms |
| [techniques/gripper-pins](techniques/gripper-pins/) | technique | Which way the jaws' pins point, and why |
| [parts/gripper-jaws](parts/gripper-jaws/) | part | Five pairs of jaws; every pair fits every frame |
| [bought/servo-9g](bought/servo-9g/), [bought/standard-servo](bought/standard-servo/), [bought/ev3-ball-caster](bought/ev3-ball-caster/) | bought | Stand-ins |

## When you change something

1. Change the source (`src/` or `lib/`), never an STL by hand.
2. Run `s488 render <item>` (OpenSCAD 2026 or later), and for the Cutebot beds `uv run parts/cutebot-pro-gripper/src/plate.py`.
3. Update the item's `DESIGN.md` with what changed and why, and `README.md` and `system488.yaml` if what a builder sees changed.
4. Check that the site can import it, with `s488 check`, and that every STL matches its source, with `s488 render --check`.
5. Look at its page: `s488 pages --serve`. The pages in `_site/` are made, so git ignores them. GitHub makes them again on each push to `main`.

The `s488` command is [s488util](https://github.com/System-488/s488util): `uv tool install git+https://github.com/System-488/s488util`. How an STL is made is in the `model` of its piece or print. What `view.yaml` can say is in [view-format.md](https://github.com/System-488/system488-spec/blob/main/packages/view-format.md).

Write for builders: generic names for generic hardware (friction pin, axle, pin hole, grid unit), numbers with units. Lengths of pins and axles are in grid units.

Shared code is in `lib/gripper/`. A change there changes every item: run `s488 render --check` first, to see which files it changes, then `s488 render`.
