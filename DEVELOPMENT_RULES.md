# PAUL AI STUDIOS — Development Rules

These rules protect working features as the project grows. They apply to every change.

## 1. Plan before changing
- Identify the feature, affected modules, data contracts and existing behavior before coding.
- Keep changes focused; do not combine unrelated refactors with feature work.
- Prefer the smallest implementation that proves the milestone.
- Update the roadmap when scope or phase order changes.

## 2. Protect existing features
- Do not delete, rename or replace a working feature without an explicit reason and a migration plan.
- Do not change a public module interface or saved-data schema casually.
- Before changing a contract, search all callers and tests.
- Preserve existing behavior unless the change is intentional, documented and tested.
- Never overwrite user project files or assets silently.
- Use backups or atomic writes for important project data.

## 3. Tests are required
For each change:
1. Add or update unit tests for the changed behavior.
2. Add integration/regression tests for affected module boundaries.
3. Run the relevant tests.
4. Run the full available test suite before declaring a milestone complete.
5. Record any test that could not be run and why.
A feature is not complete merely because it compiles or the UI appears.

## 4. Data and compatibility
- Every persisted project format must include a schema version.
- Provide explicit migrations when changing saved formats.
- Test opening projects created by the previous supported version.
- Keep sample projects for regression testing.
- Validate IDs, paths, references and required fields on load.
- Do not silently drop fields or assets that are not understood.
- Prefer relative paths inside a project package.

## 5. Dependencies and licensing
- Keep dependencies minimal and pin known-good versions.
- Check Windows 10 and Python/runtime compatibility before adding a dependency.
- Do not add a large package or model without measuring download size, disk use, RAM use and CPU/GPU needs.
- Check software, model, font, sound and asset licenses before use or redistribution.
- Record third-party components and licenses in a dependency/asset inventory.
- Do not introduce telemetry, analytics or network calls without explicit product approval.

## 6. No external services
- The application must not depend on paid services, subscriptions, cloud GPUs, hosted notebooks or external AI-provider APIs.
- Do not add API keys, secrets or credentials to the repository.
- Internal code interfaces between engines are allowed and required; they do not mean using an external service.
- Downloads needed for initial setup are acceptable, but the application should work offline afterward to the extent supported by installed tools and assets.
- Do not make Kaggle or Colab part of the workflow.

## 7. Performance guardrails
- Develop and test in low-resource mode first.
- Avoid loading all characters, textures, audio and scenes into memory at once.
- Prefer low-poly geometry, small textures and low-resolution previews.
- Profile before optimizing; record memory and frame-rate observations.
- Do not make a heavyweight local model a mandatory dependency.
- If a feature exceeds the target laptop's practical limits, defer it or make it optional.

## 8. Code quality
- Keep modules small and responsibilities clear.
- Avoid circular dependencies and hidden global state.
- Use clear names, type annotations where supported and docstrings for public interfaces.
- Validate external file inputs and handle missing/corrupt assets gracefully.
- Keep UI code separate from domain logic.
- Do not put project-specific content or personal files into source code.

## 9. Git and change management
- Work in small commits with meaningful messages.
- Keep the main branch in a working state.
- For risky changes, use a feature branch and merge only after tests pass.
- Never force-push, rewrite shared history or delete repository content without explicit approval.
- Review the diff before committing.
- Do not commit generated renders, large model weights, caches, temporary files, secrets or machine-specific settings.
- Use an appropriate .gitignore and document how to obtain optional assets.

## 10. Definition of done
A change is done only when:
- Its expected behavior is documented.
- Tests cover the important paths and pass.
- Existing milestones still work.
- Project files remain compatible or have a migration.
- Performance has been checked on the target laptop where relevant.
- Dependencies and licenses are recorded.
- The user-facing workflow and error messages are understandable.

## 11. When a change breaks something
- Stop adding features.
- Reproduce the failure with a small test case.
- Identify the first failing commit/change where possible.
- Fix the root cause rather than hiding the symptom.
- Add a regression test before continuing.
- Update docs if the expected behavior or setup has changed.

## 12. Product honesty
- Do not describe procedural templates as generative AI.
- Do not promise studio-grade text-to-video, Pixar-quality rendering or real-time performance on the current hardware.
- Clearly label experimental and optional capabilities.
- Measure first; make performance and capability claims only from repeatable tests.
