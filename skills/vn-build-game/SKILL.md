---
name: vn-build-game
description: Implement approved visual-novel scripts, assets, and staging as a genuinely runnable Ren'Py game. Use for engine capability checks, migration into Ren'Py, generation and extensions, state and save systems, reading controls, real execution, regression checks, and distribution builds. Preserve the work's expression when the initial scene compiler requires an explicit extension or migration.
---

# Implement and Verify the Game

Turn the approved creative direction into working software. Own runtime behavior, state, input, and builds; submit the playable result to content and presentation review.

Ren'Py is mandatory. Build the final game with the actual Ren'Py engine, including its supported web export when a browser target is appropriate. Custom HTML/JavaScript readers, Twine projects, and other engines cannot substitute for it; a handmade single-file HTML edition is not a final deliverable. Migrate existing adaptations into Ren'Py while preserving approved prose, media, source mappings, and useful design work. Follow the migration procedure in the runtime reference rather than discarding and regenerating those materials.

## Read the shared contract

1. Read the [project contract](../vn-direct-project/references/project-contract.md) and [quality gates](../vn-direct-project/references/quality-gates.md).
2. Read `project.json`, relevant `direction/*.md`, `script/scenes.json`, `assets/registry.json`, `state/dependencies.json`, and `state/tasks.json`.
3. Resolve the authoritative script from `authoring_mode`; preserve any outstanding authored changes.
4. Read [Ren'Py production and runtime verification](references/renpy-production.md) before engine, save, or rollback work.
5. Locate `../vn-direct-project/scripts/vn_project.py`, inspect its installed `--help`, and call shared project commands with an explicit `--project` path.

Load the scenes and assets needed for the current task while retaining global state, stable IDs, and adjacent-scene context. Do not regenerate the story from a synopsis.

## Establish inputs, outputs, and ownership

- Claim a specific task in `state/tasks.json`; verify its dependencies and approved asset versions.
- Use the project root as Ren'Py's base directory; runtime scripts and media live in `game/`. Use the contract's release paths for candidate distributions and `qa/` for execution evidence.
- Give shared scripts, asset registries, and state files one merge owner. Parallel tasks write to separate assigned paths.
- Invalidate affected approvals through the shared tool whenever content, assets, or state change.
- Route script contradictions, missing assets, and unclear staging intent to the responsible skill. Continue independent implementation that already has sufficient input.

## Verify actual execution capabilities

Detect the installed engine, version, executable path, target-platform tools, and required dependencies. Record detection commands and original results.
Check separately whether the environment can launch the game, capture real frames, inspect audio, and export the intended packages.
Resolve available dependencies through the project's approved channels. Reuse existing authorization for costs and external access.

Keep these achievements separate:

- Project files generated.
- Static checks executed by the real engine.
- Game launched in the real engine.
- Specified scenes and features actually exercised.
- Target-platform distribution built and verified.

If Ren'Py or a required runtime component is missing, first attempt normal setup through available authorized channels. If that remains blocked, continue independent Ren'Py script, asset, interface, and project work; preserve the result, record the exact missing component and attempted setup, and leave affected execution or perception reviews unverified. An unavailable display or audio path does not authorize replacing the engine or reducing the promised experience.
Never substitute a similarly named mock executable, fabricated engine log, or custom validator for genuine engine execution.
Use `record-run` for reviewed, authorized local commands; inspect its real log and exit status before making a claim. For engine acceptance, provide the actual SDK through `--renpy-sdk` and the recorded SDK origin through `--engine-provenance`, following the shared contract. Ordinary command logs alone do not qualify as Ren'Py execution evidence.

## Maintain one authoritative script

In `scene-json` mode, treat `script/scenes.json` as the content source of truth and generate engine files according to the contract.
Keep stable links between source units, scenes, beats, choices, assets, and state. Do not leave independently edited generated files as a second story source.
Treat novel text as data. Escape strings and engine text syntax explicitly; never pass source prose to `eval`, `exec`, or a command interpreter.
Put approved formatting and staging instructions in supported structured fields or reviewed engine modules. Do not infer executable commands from narrative prose.

When the initial compiler cannot express approved direction, choose the smallest appropriate implementation:

1. Extend the scene schema and compiler, with verification for the real risks introduced.
2. Implement reusable screens, transforms, or interactions as project-specific modules with clear content ownership.
3. Explicitly migrate to `renpy-native`, recording `native_scene_map`, stable beat IDs, source coverage, migration checks, and save policy.

Snapshot before migration; compare content, state, and real presentation afterward. Stop generated overwrites of native authoritative scripts.
In native mode, keep scene JSON as the contract's index; registered native files own dialogue, state, and staging.
The lightweight compiler is an engineering starting point. Its supported fields must not force demanding scenes into generic standing-character dialogue.

## Implement reading, state, and staging

Start with a runnable scene. Assign screen and style files with [interface design](../vn-design-interface/SKILL.md). The compiler creates `game/reading_ui.rpy` only if absent. Adapt or replace it, or implement a verified override. List actual implementation paths in `project.json` under `ui_sources` before the slice. Exercise the real screens after recompilation.

For [character performance](../vn-design-characters/SKILL.md), the lightweight compiler uses a different image tag for each asset ID. Explicitly hide the preceding sprite before showing a replacement within the same interaction. Test the result. For shared tags, layered attributes or bespoke portrait controls, use project-owned native code under the authority rules. Ensure referenced layers and UI assets actually reach the build. Registry entries alone do not copy files.
Implement the promised text speed, instant reveal, auto-advance, history, read-text skipping, saving, loading, exit, and resume behavior.
Distinguish backlog, rollback, and choosing again; implement the work's deliberate restrictions and clear feedback.
Provide complete navigation for each claimed input method. Check focus, input prompts, rapid advance, and pause behavior.

Keep story variables in engine-supported saveable and rollback-aware structures. Initialize new variables explicitly and maintain save versions and required migrations.
Separate route state, persistent unlocks, and player preferences. Define what restart, load, and rollback change.
Do not retain file handles, network connections, or unsupported asynchronous objects in saved state.
Coordinate camera, expressions, sound, and text around approved reading beats; avoid accumulated effects or lost information during fast, slow, automatic, or reversed reading.

Keep fonts and asset references explicit. Inspect actual CJK text, punctuation, enlarged text, narrow layouts, and the target frame size.
Provide appropriate semantics for custom controls, image text, and meaningful nonverbal scenes; honor the player's current knowledge boundaries.
Exercise core reading and custom interaction tasks on each claimed target, including comparison or inspection tools, enlarged text, saving, leaving, and returning. A fitted viewport alone does not establish that these tasks work well.
Verify audio levels, loops, fades, and voice interruption with actual audio, and obtain listening observations in scene context. Signal measurements establish engineering properties only; unavailable listening remains unverified.

## Integrate the complete work and verify it

After each batch, run shared project checks, real engine lint, relevant automated tests, and purposeful runtime interaction.
Preserve the command, engine version, exit code, log, scene/state coverage, and associated snapshot.
Check the main flow, branches, reconvergence, endings, load, rollback, restart, history, and rapid skipping using the reference matrix.
Keep representative saves for public-version compatibility checks; development versions may have a separately documented policy.

Confirm that all planned content reached the game, using source mappings to check chapters, important events, and the ending.
The first complete traversal establishes a full playable candidate. Continue the planned literary, continuous-scene, audiovisual, and usability reviews before treating it as verified delivery; page counts, consistent styling, and successful fast-forward do not establish that work.
Record automatic path traversal separately from reading and presentation review. Check precise reveal and effect boundaries at meaningful beats, including rapid advance, auto-advance, save/load, and rollback; a cue must not appear a page early or outlast its dramatic purpose.
After an actual review, register it with shared `record-review`, using its real findings, evidence files, and the contract's repeatable `--method` and `--observed` options. It records hashes and a snapshot; it does not perform the review. Supply only methods actually used and observations actually made.
Use the shared review kinds and `pass/fail/unverified` results. Structure, runtime, and presentation evidence remain distinct.
For intentionally silent designs, still obtain the contract's audio review explaining the creative decision and checking the silent experience.

## Build and hand off

Build candidate packages from approved, registered assets and record engine and dependency versions.
Do not call generation models during a rebuild. New dialogue, images, music, or voice recordings are content changes requiring new review.
Produce real Ren'Py distributions for the declared targets and verify entry points, runtime dependencies, and asset paths. Retain the actual engine build command, original outputs, and source project required to rebuild the accepted content.
Only claim platform verification where corresponding execution evidence exists; mark build-only targets accurately.
Submit the candidate to independent review, route defects to their owners, and recheck affected behavior after fixes.

Hand off:

- Authoritative script and engine-project locations, versions, and build entry points.
- Implemented content and features, remaining tasks, and precise blockers.
- Real lint, runtime, and distribution evidence tied to the candidate snapshot.
- Save policy, verified compatibility range, and tested platforms.
- Added dependencies, capability limits, and changes requiring other specialist reviews.

Mark work complete only when the agreed content and behavior have corresponding evidence. Preserve resumable state and continue after normal internal gates pass.
