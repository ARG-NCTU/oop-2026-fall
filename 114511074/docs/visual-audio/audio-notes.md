# Audio Implementation Notes

`Sound.h` declares the `Cue` enumeration and three functions: `playCue`, `enableAudio`, and `audioCheck`.

`Sound.cpp` synthesizes audio at 22,050 samples/second using short waveforms and envelopes. The music generator arranges 16 bars in A minor at 112.5 BPM.

| Sound cue | Synthesis behavior |
| --- | --- |
| `Strike` | Quick layered pitched hit |
| `Block` | Layered sustained bell-like sound |
| `Chime` | Four rising notes |
| `Treasure` | Four rising notes |
| `Finish` | Four rising notes |
| `Hurt` | Low bending tone |
| `Heavy` | Lower bending tone |
| `Defeat` | Four descending notes |

A mixer stores separate buffers for each cue and cycles through eight sound voices. `enableAudio(false)` pauses music and stops voices. `audioCheck()` checks the generated music duration, music looping, and basic sample amplitude.
