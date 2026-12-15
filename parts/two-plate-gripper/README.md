# Two-plate robot gripper

The geared gripper on a 9 g servo, for a robot built from two 11 × 19 plates with the Nezha motors between them, 3 units apart. A block between the plates' front rows holds it.

![The Gripper robot, with the can jaws](photos/gripper-robot-20261211-103703.jpg)

## How it works

The servo turns the driven gear arm. It meshes with the idler gear arm, which turns the opposite way on an axle, so the two jaws close together. The jaws pin onto the arms, so you can swap them (see [Gripper jaws](../gripper-jaws/)).

Three prints pin together. The **frame** holds the servo and the arms. Its back wall has 4 rows of 6 pin holes. The **block** pins up into the top plate's front three rows and has two rows of 5 holes in its front, which take pins into two of the frame's wall rows. Which wall rows you use sets the height:

| Post | Frame wall rows on the block, from the top | Cube jaws off the ground | Can jaws |
|---|---|---|---|
| Level | 2nd and 3rd | 16.4 mm | Yes |
| Low | 1st and 2nd | 8.4 mm | Yes |
| Front | 1st, on the block's lower row | 0.4 mm | No: the can jaws hit the caster |

The **caster post** pins into the front of the frame's floor and carries an EV3 ball caster ahead of the jaws, so the robot stands level. There is one post for each height, with its name on top.

The same frame also pins flush onto the front edge of a single 19 × 11 plate, using the three blind holes in the back edge of its floor.

## Printing

Every file is already turned the way it prints. Don't rotate it.

- 9 g frame: on its back wall.
- Mount block: flat.
- One caster post, for the height you want: on its back face.
- The driven gear arm and the idler gear arm.
- A left and a right jaw from [Gripper jaws](../gripper-jaws/).

## Putting it together

You need a 9 g servo with its two tab screws, a cross axle 3 units long, an EV3 ball caster, 31 friction pins 2 units long, and glue.

1. Slide both gear arms into the frame from the side, with their teeth meshed so the two jaws will be level.
2. Push the axle through the frame and the idler arm.
3. Set the servo to the angle you want for closed. Fit the frame over it so the spline presses into the driven arm, and screw through the servo's tabs into the frame.
4. Pin a jaw to each gear arm with two pins. The left jaw goes on the driven arm.
5. Pin the block up into the top plate's front three rows (10 pins).
6. Pin the frame's wall to the block's front (10 pins), using the rows for your height. Three more pins go from the wall into the plate's edge holes.
7. Pin the caster post into the two front holes of the frame's floor, and pin the caster onto the post.
8. Glue the pinned joints once everything fits.
