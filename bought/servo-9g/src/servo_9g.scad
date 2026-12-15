// The 9 g micro servo stand-in, alone, in the servo's own coordinates.
// The model is servo_model() in lib/gripper/servo_frame.scad, drawn from the
// measurements in DESIGN.md; this file only draws it by itself.
include <../../../lib/gripper/servo_frame.scad>
servo = "9g";
show_part = false;
servo_model();
