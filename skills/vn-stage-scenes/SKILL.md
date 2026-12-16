---
name: vn-stage-scenes
description: Integrate adapted scenes, characters, art, and sound into playable visual-novel direction. Use for storyboards, blocking, gaze, text presentation, audiovisual timing, interaction feedback, and complete scene integration, or to fix mechanical sprite changes, pacing failures, premature revelations, and playback errors during skipping or rollback.
---

# Stage the story as a playable experience

## Read first

- Read the shared [project contract](../vn-direct-project/references/project-contract.md) and [quality gates](../vn-direct-project/references/quality-gates.md).
- Read `project.json`, source mappings, adaptation decisions, visual, character, and sound direction, authoritative scenes, and the asset registry.
- Use [scene direction and playback checks](references/staging.md) when working on rhythm, viewpoint, input, or audiovisual state.
- Work from the current authoritative scenes and recorded adaptation decisions. Return unresolved motivation or plot problems to adaptation.

## Establish authority and production state

- In `scene-json` mode, `script/scenes.json` is authoritative; exported scripts, previews, and staging notes must not become competing story sources.
- The base compiler executes only the beat types in the shared contract. Descriptions in `design`, `staging`, or `timing` do not execute themselves.
- Implement staging in Ren'Py. For advanced presentation, add project-specific Ren'Py behavior or explicitly migrate to `renpy-native` under the shared contract. A browser mockup or custom HTML runtime does not fulfill scene integration; a web build must come from actual Ren'Py.
- Before migration, snapshot content, record the change, preserve stable IDs and source coverage, populate `native_scene_map`, and stop generated overwrites.
- In native mode, the registered native files own dialogue, state, and direction; keep scene JSON as an index and verify native control flow in the engine.
- Check scene, asset, and direction versions before editing. Do not integrate an outdated master or obsolete dialogue.
- Use explicit placeholders for rehearsal when necessary; a placeholder scene remains unfinished production.
- Continue authorized reversible work and internal review. Escalate only decisions that materially affect unestablished scope, authority, or commitments.
- Follow designated ownership when changing shared scene, registry, task, or dependency files.

## 1. Establish each scene's dramatic task

1. Describe what changes between entry and exit: information, relationship, intention, risk, emotion, or space.
2. Identify viewpoint, what the player knows, what each character knows, and misunderstandings or uncertainty that must remain.
3. Find the source's meaningful beats: setup, action, response, pause, reversal, revelation, and aftermath.
4. Identify language, sounds, and images that must survive adaptation. Preserve useful description and avoid illustrating every metaphor literally.
5. Define the scene's intended feeling and development; speed, density, absurdity, exuberance, and stillness can each be appropriate.
6. Run the [scene production pass](references/staging.md) before final asset production: map attribution, important object/action states, picture changes and sound cues to the authoritative beats. Register missing poses, props, CG variants, sounds, script clarifications, and interaction dependencies while they can still be produced.

## 2. Direct composition, space, and bodies

Rehearse the [chosen portrayal](../vn-design-characters/SKILL.md) with [interface design](../vn-design-interface/SKILL.md). Preserve deliberate absence, verify that the speaker and listener read as intended, and request missing poses, inserts or layout fixes at the exact failing beats. When a sprite changes, check that the old figure disappears and any listener remains.

1. Use storyboards or lightweight rehearsal to establish major compositions, gaze, movement direction, and focal changes.
2. Make standing, seating, and contact with objects physically coherent, including relative scale, perspective, and occlusion.
3. Give speakers and listeners meaningful performances. Tension, averted gaze, or an interrupted gesture may communicate more accurately than a facial swap.
4. Change distance, orientation, and attention with the relationship; avoid placing every conversation in symmetrical frontal poses by default.
5. Give camera changes an informational or emotional purpose. Use stillness, darkness, empty space, or partial views when they preserve the intended experience.
6. Maintain spatial causality in action, setup and reveal order in comedy, and breathing room where a quiet scene needs it.
7. Inspect images, sound, displayed names, exposed filenames, and interfaces for information revealed before its narrative time.
8. Organize changes as a coherent scene language; do not add arbitrary movement, zooms, or flashes to every line.

## 3. Direct text and reading rhythm

1. Form display units around meaning, tone, reveal order, and visual attention instead of mechanically splitting by character count.
2. Distinguish dialogue, inner speech, narration, documents, and other layers using the work's validated presentation rules. Preserve the authored speaker/quotation metadata and permitted visible identity. A section heading or a portrait of the listener does not by itself identify the current speaker; verify short exchanges and attribution after history or save/resume.
3. Check line wrapping, long names, quotation marks, punctuation, long passages, glyph coverage, and text scaling at actual widths.
4. Coordinate page advance and animation without covering unread material or repeatedly imposing unnecessary waits.
5. Explain the narrative role of significant pauses and provide the agreed skipping or adjustable behavior. Bind each important cue to its semantic beat and the actual Ren'Py interaction or reveal event; verify that a silence after speech starts after that speech, rather than at entry to its containing page.
6. Make automatic advance respect text length, voice completion, and user settings rather than a single fixed interval.
7. Place expression changes, physical actions, and discoveries intentionally relative to speech: an early reaction and a change after speaking can imply different meanings. Deliberate stillness is valid; a printed performance direction alone does not establish that its intended effect has been staged.

## 4. Integrate sound and interaction

1. Bind music, ambience, effects, and voice cues to scene state and narrative events using the sound plan.
2. Check whether image and sound excessively duplicate emphasis or remove intended uncertainty; use silence where the work supports it.
3. For each choice, confirm that players can understand the intended action, the character can plausibly take it, and the consequence matches the framing.
4. Use role expression, attention, or exploration order when they serve the agreed adaptation; do not independently invent new branching endings.
5. Give supporting mechanisms a clear narrative purpose, feedback, and exit. Check whether they obstruct the intended reading flow.
6. Test a new interaction in a representative passage before expanding it. Visual novels do not require a fixed quota of choices or minigames.
7. Preserve necessary reading and accessibility information in custom interfaces, timed reveals, and exceptional sequences.

## 5. Implement and replay in the actual engine

1. Compile or integrate through the active Ren'Py authoring mode, then run the game and inspect real missing references, exceptions, and logs.
2. First complete a representative slice that exposes cross-discipline risks; then extend scene by scene while maintaining ordinary-scene quality.
3. Check entry from the scene start, relevant branches, saved games, rollback, and supported chapter navigation.
4. Give camera, sprites, text, audio levels, ambience, and overlays explicit lifecycles: initialize, change, clean up, and restore them deliberately.
5. Under rapid input, finish or skip animation to the intended state without accumulating queues, losing text, or crossing the wrong event.
6. Ensure rollback restores story variables correctly and history replay does not execute story actions or unlocks again.
7. Replay both ordinary and difficult passages under manual and automatic reading, rapid advance, read-text skipping, and save/load; inspect the meaning and order of important cues as well as their final state. Check reduced motion and declared inputs where relevant.
8. Preserve actual playback evidence, discovered problems, and retest results. Screenshots and successful compilation establish only their respective scopes.
9. Cover relevant branch entry states and downstream joins through a justified plan; do not claim exhaustive coverage without executing it.
10. Keep unavailable engine or device validation explicitly unverified and register the concrete remaining check.

## 6. Verify the complete experience

1. Read adjacent scenes and chapters continuously for emotional, spatial, sonic, character, and information continuity.
2. Check necessary setup before major events and the intended aftermath afterward, including deliberate open endings.
3. Inspect repeated assets and routines for fatigue. Add variation for a narrative reason rather than increasing effects indiscriminately.
4. Include the opening, ordinary passages, long conversations, action, turns, all committed endings, and the complete product interface.
5. Include first launch, title, settings, interruptions, resumption, chapter boundaries, the final scene, credits, and return to the menu.
6. Distinguish agent review, automated playback, and human playtesting; retain uncertainty when actual player evidence is absent. Compare actual candidate treatments when a consequential artistic uncertainty remains; assess the observed effect, without imposing portrait, expression, motion, or revision quotas.
7. Record technical playability, content completeness, and experiential acceptance separately.

## Deliverables, acceptance, and revision

- Deliver authoritative scene changes, real engine implementation, `direction/stage-direction.md`, and actual playback evidence.
- Submit shared task, dependency, and defect updates through their owner and hand the complete build to testing and release.
- For each completed scene, verify actual assets, text, interactions, sound commitments, exits, and reachable continuation without unregistered placeholders.
- Return causal or character failures to adaptation, direction failures to visual or sound development, and asset defects to production; repair timing and state integration here.
- After an upstream change, invalidate and replay affected scenes and neighboring transitions. A version-label change cannot restore acceptance.
- Define a concrete experiential problem, revision hypothesis, comparison, and exit condition for each polish cycle.
- Once the evidence supports the intended result, address remaining work rather than repeating unmotivated revisions.
