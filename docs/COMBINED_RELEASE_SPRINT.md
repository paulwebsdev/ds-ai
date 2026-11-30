# Combined Release Sprint — Integration Foundation

This sprint consolidates the remaining planned work (Batches 6–9) into one integrated release effort. It does not mark the application finished until the complete workflow has passed local browser and Windows laptop tests.

## Delivered in this integration foundation
- A renderer-independent hierarchical rig evaluator using the existing humanoid rig contract.
- One shared-time character performance sampler for joint rotations, expression values and viseme values.
- A production packet builder that validates the project, scene manifest, selected cast, rig references, animation bone IDs and render limits before a scene render is attempted.
- Conservative low-resource defaults: 480px wide, 8 FPS and a bounded frame schedule.
- Regression tests for hierarchy evaluation, performance sampling, production packet validation and safety limits.

## Remaining release gates
1. Connect the production packet to the 3D stage and scene renderer.
2. Replace the separate character-segment preview assumptions with rig-contract-driven actor evaluation in the stage.
3. Connect shot timing/camera changes and environment data to the same scene clock.
4. Feed rendered frames and audio cues through the existing movie-production/export path.
5. Improve facial performance controls and connect them to expression/viseme tracks.
6. Run full regression tests and browser checks; test WebGL2, audio playback and WebM export on the target Windows laptop.
7. Package a local Windows launcher and document backup/restore.

## Important scope boundary
This is an integration foundation, not proof of cinematic 3D skinning, neural text-to-video, automatic phoneme recognition, MP4 export or high-quality neural voice generation. Those capabilities are not assumed to run on the current 4 GB RAM / Intel HD 520 laptop.
