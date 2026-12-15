# 9 g micro servo: how it was measured

Measured with calipers (`views/servo_9g_dims.png`). A downloaded model had the heights wrong, so this one is drawn from boxes and cylinders in `servo_model()` in `lib/gripper/servo_frame.scad`.

| What | Value |
|---|---|
| Case, across × along | 12.35 × 22.85 mm, with clearance |
| Case height, bottom to the top of the case | 22.2 mm |
| Mounting tabs | 18.0 to 20.58 mm up; 11.96 mm wide; 32.45 mm end to end |
| Tab holes | 2.25 mm, 27.75 mm apart |
| Spline | 4.5 mm across, its axis 5.375 mm toward one end of the case, top 31.88 mm up |
| Gear head | Flat-topped, with a lobe toward the middle of the case |

Servos sold as "9 g" vary by a few tenths of a millimetre. Check yours before you design a tight fit.
