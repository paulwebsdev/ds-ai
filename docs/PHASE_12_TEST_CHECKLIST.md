# Phase 12 — Character Animation Rendering

Workflow: set Character ID to match track target IDs; optionally import rig + pose JSON; import animation or lip-sync JSON; choose Idle, Walk, Run, Wave or Turn; preview; export numbered PNG frames; add the individual frames to Movie Assembly.

Implemented: hierarchical 20-bone rig data, joint-rotation interpolation, action presets, imported animation/lip-sync tracks, approximate viseme mouth shapes, PNG sequence export, Python sampling contracts and tests.

Limitations: articulated 2D puppet renderer, not true 3D mesh skinning. Z-axis rotations are visualized; X/Y rotations are not. Lip-sync is approximate viseme timing, not waveform phoneme alignment. Frames download individually; allow multiple downloads. Use short clips and low resolution on a 4 GB laptop.
