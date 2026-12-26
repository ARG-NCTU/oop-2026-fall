# Combat Animation Notes

`UIAnimation.cpp` contains `UI::drawStrike()`.

- A combat effect is skipped when there is no target or once 0.65 seconds have passed.
- The early sweep is drawn within the first 0.30 seconds.
- A curved blade trail and sparks are drawn while `t < 0.41` seconds.
- A cat-claw animation is drawn while `t < 0.47` seconds when the claw action is active.
- A delayed incoming strike is shown between 0.18 and 0.45 seconds when damage was taken.
- A circular guard effect can be shown before 0.50 seconds.
- Damage numbers are drawn for dealt and received damage.

These timings describe the source code; they are not a claim that a new visual test has been run.
