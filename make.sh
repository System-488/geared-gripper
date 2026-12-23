#!/bin/bash
# Export every STL in this package from its OpenSCAD source.
#
#   bash make.sh [item ...]     items: two-plate cutebot nezha standard tilt-pan jaws bought (default: all)
#
# For each item it writes:
#   parts/<item>/stl/       the prints, already turned the way they go on the printer
#   parts/<item>/assembly/  each piece in place on the robot, for the 3D view and drawings
# The settings here are the same as each item's `model` blocks in system488.yaml.
set -e
cd "$(dirname "$0")"
S="openscad --backend=manifold --export-format=binstl"
command -v openscad > /dev/null || S="/Applications/OpenSCAD.app/Contents/MacOS/OpenSCAD --backend=manifold --export-format=binstl"
LIB=lib/gripper

# out <file> <scad> [-D ...]: one export, in the background
out() {
  local f=$1 src=$2; shift 2
  mkdir -p "$(dirname "$f")"
  ( $S -o "$f" "$@" "$src" 2>&1 | grep -iE '^error|warning:' | sed "s#^#$f: #" || true; echo "$f" ) &
}
# arms and jaws shared by several items
idler()  { out "$1/stl/idler_arm.stl" $LIB/jaws.scad -D 'part="nub_print"' -D side=1 -D '$fn=72'; }
spline9g() { out "$1/stl/9g_spline_arm.stl" $LIB/servo_frame.scad -D 'part="spline_arm"' -D 'servo="9g"'; }

for item in ${*:-two-plate cutebot nezha standard tilt-pan jaws bought}; do case $item in
two-plate)
  d=parts/two-plate-gripper; src=$d/src/two_plate.scad
  out $d/stl/9g_frame.stl $src -D 'part="print_frame"' -D '$fn=64'
  out $d/stl/two_plate_block.stl $src -D 'part="print_block"' -D '$fn=64'
  for st in level low front; do out $d/stl/post_$st.stl $src -D 'part="print_post"' -D "stance=\"$st\"" -D '$fn=64'; done
  spline9g $d; idler $d
  # in place: the level stance with the can jaws, as on the Gripper robot
  for c in frame block post pins servo spline_arm idler_arm left_ext right_ext axle caster; do
    out $d/assembly/$c.stl $src -D 'ext="can"' -D 'stance="level"' -D "show=\"$c\""
  done ;;
cutebot)
  d=parts/cutebot-pro-gripper; src=$d/src/cutebot.scad
  out $d/stl/9g_frame.stl parts/two-plate-gripper/src/two_plate.scad -D 'part="print_frame"' -D '$fn=64'
  out $d/stl/cutebot_tab.stl $src -D 'part="print_tab"' -D '$fn=64'
  out $d/stl/post_cutebot.stl $src -D 'part="print_post"' -D '$fn=64'
  spline9g $d; idler $d
  for c in frame tab post pins servo spline_arm idler_arm left_ext right_ext axle caster; do
    out $d/assembly/$c.stl $src -D 'ext="cube"' -D "show=\"$c\""
  done ;;
nezha)
  d=parts/nezha-motor-gripper; src=$d/src/nezha.scad
  out $d/stl/nezha_frame.stl $src -D 'part="frame"'
  out $d/stl/post_cutebot.stl parts/cutebot-pro-gripper/src/cutebot.scad -D 'part="print_post"' -D '$fn=64'
  out $d/stl/nezha_drive_arm.stl $LIB/jaws.scad -D 'part="nub_print"' -D side=-1 -D '$fn=72'
  idler $d
  for c in frame motor motor_nub idler_nub left_ext right_ext post caster pins; do
    out $d/assembly/$c.stl $src -D 'ext="cube"' -D "show=\"$c\""
  done ;;
standard)
  d=parts/standard-servo-gripper; src=$d/src/standard.scad
  out $d/stl/standard_frame.stl $src -D 'part="frame"'
  out $d/stl/standard_spline_arm.stl $src -D 'part="spline_arm"'
  idler $d
  for c in frame servo spline_arm idler_arm left_ext right_ext axle; do
    out $d/assembly/$c.stl $src -D 'part="assembly"' -D 'ext="cube"' -D "show=\"$c\""
  done ;;
tilt-pan)
  d=parts/tilt-pan-9g; src=$d/src/tilt9g.scad
  out $d/stl/frame.stl $src -D 'part="frame"'
  out $d/stl/table.stl $src -D 'part="table"' -D '$fn=64'
  for p in frame:pan_frame spline_plate:spline_plate; do out $d/stl/${p#*:}.stl $d/src/pan9g.scad -D "part=\"${p%:*}\"" -D '$fn=64'; done
  out $d/stl/spline_arm.stl $LIB/servo_frame.scad -D 'part="spline_arm"' -D 'servo="9g"'
  out $d/stl/right_arm.stl $LIB/jaws.scad -D 'part="nub_print"' -D side=1 -D '$fn=72'
  for c in frame:frame spline:spline_arm bottom:bottom_arm table:table pan_plate:spline_plate pan_frame:pan_frame servo:servo pan_servo:pan_servo; do
    out $d/assembly/${c#*:}.stl $src -D 'part="world"' -D theta=-90 -D "show=\"${c%:*}\""
  done ;;
jaws)
  d=parts/gripper-jaws
  for a in ball cube cube_low cube_short can; do for side in left right; do
    n=-1; [ $side = right ] && n=1
    out $d/stl/${a}_$side.stl $LIB/jaws.scad -D 'part="print"' -D "arm=\"$a\"" -D side=$n
  done; done ;;
bought)
  out bought/servo-9g/stl/servo.stl bought/servo-9g/src/servo_9g.scad
  out bought/ev3-ball-caster/stl/caster.stl bought/ev3-ball-caster/src/caster.scad -D '$fn=48' ;;
*) echo "unknown item $item" >&2; exit 1 ;;
esac; done
wait
