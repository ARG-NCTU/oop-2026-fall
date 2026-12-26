# UI Palette and Sprite Rendering

`UIColors.h` defines four shared RGB colors:

| Constant | RGB | Used for |
| --- | --- | --- |
| `gold` | `0xffdf58` | Highlight and combat effects |
| `mint` | `0x64ffe0` | Guard and certain sprite colors |
| `rose` | `0xff82ab` | Hit effects |
| `gray` | `0xe1c5ff` | Shared neutral color |

`UIDrawing.cpp` uses the SFML vertex array for rectangles, and flushes queued rectangles before drawing text. Its sprite renderer translates the characters `owbgrRGtmvVp` into colors, with `.` treated as transparent.

A locked gate can be drawn in a different color when monsters remain on the floor.
