---
name: vn-produce-art
description: Produce, edit, and verify actual visual assets for a novel adaptation using its established visual direction. Use for character masters and performance variants, backgrounds, key illustrations, props, interfaces, and motion assets, or to repair identity drift, poor composition, missing files, and invalidated assets.
---

# Produce art that works in the complete scene

## Read first

- Read the shared [project contract](../vn-direct-project/references/project-contract.md) and [quality gates](../vn-direct-project/references/quality-gates.md).
- Read `project.json`, visual and character direction, representative validated screens, authoritative scenes, the asset registry, tasks, dependencies, and related defects.
- Use [art production and acceptance](references/art-production.md) when writing production briefs, making variants, or diagnosing continuity problems.
- Return unresolved art-direction decisions to `vn-develop-visuals`; do not silently replace the approved visual language while making assets.

## Establish real production capabilities

1. Check available generation, reference-image editing, layers, transparency, export, compositing, and preview capabilities.
2. Use the documented functions of actual connected tools. Do not invent model controls, output paths, file formats, or editable layers.
3. Preserve usable masters and production sources. If a tool cannot provide the required editability, record the limitation and choose a viable workflow.
4. Record provenance and the basis for permitted use of imported art, fonts, textures, and other materials. Studying a reference does not authorize copying it into the game.
5. Evaluate generated assets under the actual service terms and project use; generation alone does not establish cleared rights.
6. A prompt, thumbnail listing, or remote result without an accessible usable file is unfinished production.
7. Continue authorized reversible work. Handle genuinely new cost or authorization requirements through the project director, without requesting approval for each image.

## 1. Plan resources across the complete work

1. Derive asset needs from all authoritative scenes, including ordinary passages, transitions, endings, and product screens.
2. Assign stable asset IDs and connect each resource to source evidence, narrative function, and intended scene use.
3. Include body actions and listener reactions, required background states, significant props, and interface states alongside facial expressions.
4. Prioritize by narrative importance, reuse, uncertainty, and the damage an inadequate asset would cause.
5. Set resource scope through the work's requirements; do not impose a minimum count of illustrations, expressions, or backgrounds.
6. Separate masters, constrained variants, unique moments, interface resources, and temporary prototypes in the production plan. Use the [production-unit workflow](references/art-production.md) to decide which performance, object, and event states need editable layers, aligned image variants, or an additional shot before producing a batch.
7. Register ownership and dependencies before parallel work. Submit shared-file changes to their designated owner.

## 2. Build and verify masters

1. Obtain approved references from [character design](../vn-design-characters/SKILL.md) before dependent event illustrations. That lead owns character masters and variants. Produce assigned parts under that direction, with one owner per file. Preserve intentional absence and limited views.
2. Produce environment masters with coherent layout, perspective, scale, movement routes, contact surfaces, and lighting.
3. Establish recurrent objects and spatial relationships before making dependent illustrations or animation.
4. Combine masters with each other, actual text, and interface elements at target resolution.
5. Check relative scale, gaze, feet or seating contact, occlusion, lighting compatibility, and usable text areas.
6. Verify the most difficult representative interaction before committing to a large batch.
7. Record approved master versions and lineage; an attractive isolated portrait cannot establish scene-ready character acceptance.

## 3. Produce constrained variants and unique assets

1. Reuse the approved master as the appropriate reference and specify what may change and what must remain fixed.
2. Prefer controlled editing or reusable components when available; independent regeneration can cause identity and costume drift.
3. Express intention through posture, hands, weight, gaze, distance, and listener behavior when the scene needs it.
4. Organize changes by relationship, circumstance, and story progression rather than a universal emotion grid.
5. Produce small coherent batches, inspect their consistency, and fix a systemic problem before expanding production.
6. For key illustrations, verify the identities, anatomy, contact, props, spatial logic, and information available at that story moment.
   Compare visible details with the exact passage being shown, including claims that an object, trace, person, or action is absent. A generated background must not silently contradict a witness or settle an intentionally uncertain fact. Deliberate subjectivity or visual contradiction needs a source-based interpretation and scene review.
7. For backgrounds, preserve layout and geography across time, weather, camera position, and narrative changes.
8. For animation, validate poses, transitions, clipping, timing, and a suitable still or reduced-motion presentation.
9. Supply the specific illustration, icon, texture and state exports assigned by [interface design](../vn-design-interface/SKILL.md). Inspect them in actual layouts.
10. Preserve intentional differences across narrative layers without allowing accidental stylistic drift.

## 4. Save, register, and technically inspect actual files

1. Obtain and save the real output through the tool's supported workflow; check that the file exists, is nonempty, and decodes successfully.
2. Verify dimensions, format, transparency, color handling, compression, and the actual Ren'Py import requirements. Integrate approved exports into the authoritative Ren'Py project; a separate browser display does not verify their in-game use.
3. Inspect cutouts against both light and dark backgrounds for halos, unintended backdrops, cropping, and missing edges.
4. Keep localizable interface text in the text-rendering system when possible. If lettering is intentionally baked into art, plan its language variants explicitly.
5. Retain relevant editable sources and associate them with runtime exports; record actual editability rather than assuming it.
6. Register every resource using the shared contract: `id`, `kind`, `path`, and `status`, plus its master, version, and dependencies where applicable.
7. Before `approved`, compute the file's actual `sha256`, record `provenance.method/detail`, and provide `rights.status: cleared` with a concrete `rights.basis`.
8. Keep incomplete resources `planned` or `draft`; mark rejected or invalidated resources with the matching contract status.
9. Do not label an asset approved merely because the generation call succeeded or a file passed technical checks.

## 5. Validate artistic and integrated quality

1. Inspect identity continuity, body plausibility, expression, costume, and meaningful details against the approved masters.
2. Inspect performance against the intended action and relationship; a generic attractive face may fail the scene.
3. Composite actual exports with backgrounds, lighting, camera framing, interface, and text in the game. Verify that the current passage's essential object, gesture, or expression remains visible under each supported text size and layout; an image can contain the right detail while the dialogue pane hides it.
4. Inspect consecutive shots and expression changes for jumps, sliding, inconsistent scale, and broken contact.
5. Check spoilers in visible details, names, thumbnails, and exposed metadata; respect the scene's information boundaries.
6. Verify actual target resolutions, scaling, crop behavior, loading, memory use, and representative supported devices.
7. Save representative evidence and record exactly what was inspected. A standalone render cannot prove engine integration.
8. Confirm full-work coverage and remove unacknowledged placeholders from accepted scenes.

## Deliverables and revision

- Deliver actual visual files, relevant masters and editing sources, and `direction/art-production.md` documenting production decisions and limitations.
- Submit registry and dependency updates to their owner, with evidence linked to the current content snapshot.
- Return local defects to the affected asset; return repeated identity or lighting failures to the master; return interpretive failures to visual direction.
- Invalidate dependent variants and scenes when a master, costume, layout, or source assumption changes.
- Recheck affected compositions and adjacent scene transitions after replacement; renaming a file does not restore acceptance.
- Keep unsatisfied tasks open with exact missing outputs or checks. Do not count prompts, placeholder files, or uninspected batches as finished art.
- Distinguish asset completion from scene acceptance. A coherent set of illustrations still requires visual inspection in consecutive Ren'Py scenes with real text and input. Record the actual visual observations and retain composed-scene evidence; file hashes and isolated contact sheets support different checks.
