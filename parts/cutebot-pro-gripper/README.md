# Cutebot Pro gripper

The geared gripper on a 9 g servo, on the front of the ELECFREAKS Cutebot Pro. A tab screws to the two bosses on the robot's nose, and an EV3 ball caster ahead of the jaws holds it level.

![The prints on one bed](views/cutebot_set_plate.png)

## How it works

The servo turns the driven gear arm. It meshes with the idler gear arm, which turns the opposite way on an axle, so the two jaws close together. The jaws pin onto the arms, so you can swap them (see [Gripper jaws](../gripper-jaws/)).

Three prints pin together:

- The **frame** holds the servo and the arms. It is the same print as the [two-plate robot gripper](../two-plate-gripper/)'s.
- The **tab** lies on the robot's nose. Two M3 screws go through it into the nose's bosses, and five pins in its front edge go into the top row of the frame's back wall.
- The **caster post** pins into the front of the frame's floor and carries the caster.

With the tab on the top row, the cube jaws are 4.0 mm off the ground.

## Printing

Every file is already turned the way it prints. Don't rotate it. Print the frame, tab, post and both gear arms, and a left and a right jaw from [Gripper jaws](../gripper-jaws/).

To print everything at once, use `cutebot_set.stl`: all of it on one bed, with the cube jaws and the can jaws. To print on two printers, use `cutebot_set_body.stl` and `cutebot_set_arms.stl`.

## Putting it together

You need a 9 g servo with its two tab screws, a cross axle 3 units long, 2 M3 socket-head screws, an EV3 ball caster, 13 friction pins 2 units long (7 to join the prints, 2 for the caster, 4 for the jaws), and glue.

1. Slide both gear arms into the frame from the side, with their teeth meshed so the two jaws will be level.
2. Push the axle through the frame and the idler arm.
3. Set the servo to the angle you want for closed. Fit the frame over it so the spline presses into the driven arm, and screw through the servo's tabs into the frame.
4. Pin a jaw to each gear arm with two pins. The left jaw goes on the driven arm.
5. Pin the tab into the top row of the frame's back wall.
6. Screw the tab to the nose's bosses.
7. Pin the caster post into the two front holes of the frame's floor, and pin the caster onto the post.
8. Glue the pinned joints once everything fits.
