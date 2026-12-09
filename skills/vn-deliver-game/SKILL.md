---
name: vn-deliver-game
description: Freeze and deliver a complete visual novel, maintainable project, and real production assets. Use for candidates, final handoff, updates, and authorized release preparation, including distribution checks, manifests, provenance, editability, save policy, and rebuild instructions. Distinguish internal candidates, verified delivery, and public publication; never present missing assets or prompts as a finished game.
---

# Freeze, Deliver, and Maintain the Work

Deliver produced and verified content as a playable, maintainable Ren'Py work. Explain the completed scope, actual evidence, and remaining limits so the user can play or continue production. A real Ren'Py web export is eligible; custom HTML/JavaScript, Twine, other engines, and handmade single-file readers are not final substitutes. Route existing projects through the build skill's migration procedure while preserving useful approved work.

## Inspect the candidate

1. Read the [project contract](../vn-direct-project/references/project-contract.md) and [quality gates](../vn-direct-project/references/quality-gates.md).
2. Read `project.json`, full source coverage, authoritative script locations, `assets/registry.json`, task state, and defects.
3. Confirm that `qa/` evidence belongs to this candidate and affected old conclusions have been invalidated.
4. Read the [delivery and maintenance protocol](references/release-protocol.md) and apply it to the actual delivery goal.

Do not freeze from a previous message saying "done." Inspect real files, approved media, distributions, and acceptance records.

## Identify the handoff status

Follow the shared distinction between prototypes, internal candidates, and complete delivery. Do not invent conflicting gate states.
Check the promised adaptation scope against the actual whole work, chapters, important events, and ending.
Never label an opening slice, script, image folder, music prompt, or production checklist as a complete visual novel.
Reaching the ending for the first time establishes a full playable candidate. Completion also requires the planned literary, continuous-scene, audiovisual, and target-task reviews with their actual observations and resolved findings.
A build with required audiovisual or usability review still unperformed may be handed over as a review candidate; do not freeze it as verified delivery or describe it as a polished final work. Continue independent work and identify the exact missing review or capability.
Without human testing, an otherwise internally verified candidate may be delivered accurately with `human_playtest_verified: false`. This allowance does not waive agent-performable presentation reviews or justify replacing unavailable listening with signal statistics.
If `public_release` is true, satisfy the contract's full human-playtest requirement before public-release readiness; continue all authorized internal work while that evidence is missing.

If a concrete gap blocks completion, report it with existing artifacts and a resumption path. Continue independent work that can be finished.
A passing structural check cannot offset missing chapters, required media, serious save errors, or unsupported character distortion.

## Freeze a traceable version

Verify source version, authoring mode, approved direction, formal assets, and actual Ren'Py dependencies. Inspect the build provenance and entry point; an engine label in project metadata does not establish that the package uses it.
Require the shared contract's qualifying Ren'Py build and playtest receipts, with SDK identity and provenance tied to the executed commands. Package a web export with its complete runtime; a bare `.html` or `.htm` file cannot be frozen as the final package.
Locate `../vn-direct-project/scripts/vn_project.py`, inspect the installed help, and invoke shared commands with `--project`.
Use `check`, `snapshot`, and the release `gate` before `freeze`; provide at least one actual distribution beneath `release/` through `--package`, repeating that option for additional packages.
Use `verify-freeze` to confirm that inputs, evidence, and package hashes still match.
Follow the installed command's actual options and schema. Preserve failed results rather than replacing them with a manual success summary.
Bind the release manifest to the actual files, checksums, build, and evidence. Content changes after freezing require a new candidate and relevant rechecks.

Build only from approved real assets. Rebuilding must not request fresh dialogue, images, music, or voice generation.
Retain generation receipts and existing outputs; check them before resuming or rebuilding to avoid repeating successful paid operations.
Record asset changes separately from repackaging. Do not hide changed content under an unchanged manifest.

## Verify the actual distribution

Launch from the candidate distribution and check the real entry point, asset paths, dependencies, exit, and resume behavior.
Obtain evidence for each claimed platform; separate build-only targets from platforms on which the package actually ran.
Name the tested operating system, engine or browser, input method, and device or emulation. Viewport tests must not become claims of real-device or different-browser verification. Confirm that the target's core tasks remain usable, including work-specific interaction and return from interruptions.
A source-only handoff must be described as a project handoff, not a ready-to-play distribution.
Confirm that default play does not depend on development-only absolute paths, omitted files, private accounts, or model services.
If runtime networking is an explicit project feature, verify dependencies, configuration, and offline failure behavior and describe them clearly.

Recheck save locations, version compatibility, and update instructions. Public updates require representative old-save and unlock checks.
After packaging and launch checks, confirm that content and audiovisual reviews still refer to the same accepted inputs.
If an execution environment is unavailable, preserve reproducible steps and unverified status; never invent cross-platform pass results.

## Assemble project and assets

Include the actual authoritative script, engine project, pinned dependencies, and build entry point, preserving source-to-scene mappings.
Include the review evidence needed to assess material claims: relevant original execution outputs, actual frames or media references, continuous-scene observations, defect resolutions, and review limits. A summary reporting that these checks occurred cannot replace their evidence. Verify the supplied project can rebuild the accepted content without regenerating media.
Include existing character/location masters, approved images, audio, and necessary production material within the actual recipient's permissions.
Record real editability: layered source, flat image, raw recording, stems, mix, or licensed finished asset.
Do not promise original layers from a flat image or describe a mixed track as a complete multitrack project.
Where licensing permits embedding but not separate redistribution, provide lawful configuration and acquisition information rather than unauthorized raw-asset packages.

Check provenance and attribution for the source edition, fonts, music, effects, art, voice, and their intended uses.
Distinguish user-supplied, original, generated, and licensed assets, retaining actual evidence.
Record unresolved scope accurately and apply it to private use or public release as relevant; do not demand unrelated proof.
Remove secrets, private credentials, temporary signed links, and unrelated sensitive development files.

## Provide a usable handoff

Use clear project filenames and explain:

- Which package to launch, with verified platforms and input methods.
- What complete content is included and how its reading/interaction works.
- Where the playable game, authoritative project, and editable material are located.
- How to rebuild in the recorded environment and invalidate evidence after changes.
- Save location, compatibility policy, known issues, and unperformed external testing.
- Applicable source/asset attribution, usage scope, and necessary instructions.

Report results and consequential creative decisions rather than dumping engineering logs into the main explanation.
When the user requests files, provide real files and accessible paths. Do not claim delivery without successful creation and transfer evidence.

## Handle public release and maintenance

Only publish, upload to a store, or message external parties within the user's actual authorization.
Read current official platform rules when preparing publication. Match store text, supported features, content disclosures, and generated-content statements to the real build.
Studying Steam or completing a local distribution does not authorize public publication.

For updates, load the delivered manifest and authoritative version, reproduce the issue, and propagate changes through dependencies.
Keep the prior build and migration record. Recheck affected content, assets, saves, and platforms before producing a new manifest.
In final reporting, distinguish complete production, internal review, platform verification, human feedback, and public publication.

Preserve resumable task state and a maintenance entry point. Do not hide unfinished required work in an appendix or an unspecified future-polish promise.
