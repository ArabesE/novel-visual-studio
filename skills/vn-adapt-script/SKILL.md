---
name: vn-adapt-script
description: Adapt a complete novel into traceable, editable visual-novel scenes while preserving its language, characters, causality, and productive ambiguity. Use for scene planning, full script drafting, source-to-scene coverage, branch writing, literary revision, or changes that affect dialogue, narration, knowledge, and endings.
---

# Adapt the script

Turn the agreed source scope into a complete script that works through text, images, sound, and player participation.
Preserve the particular work's value rather than optimizing for short dialogue, more branches, or a standard dramatic formula.
Use the game's agreed language. Write project outputs outside the installed plugin.

## Read in this order

1. Read the shared [project contract](../vn-direct-project/references/project-contract.md) and relevant [quality gates](../vn-direct-project/references/quality-gates.md).
2. Read `project.json`, especially `scope`, `language`, `authoring_mode`, `entry_scene`, and the assigned task's ownership.
3. Read source analysis, characters, information boundaries, creative direction, and experience design under `direction/`.
4. Read the actual source units involved, including surrounding setup and later payoff; analyses do not replace the source.
5. Read current `script/scenes.json`, `source/coverage.json`, `source/editorial-review.json`, relevant dependencies, and open editorial findings.
6. Use [adaptation decisions](references/adaptation-decisions.md) when choosing treatments, revising voice, or evaluating branches.

If the project lacks full analysis, return unsupported global decisions to source analysis while doing bounded local work.
Only the assigned serial owner edits shared JSON; parallel writers submit separately owned proposals for integration.
Follow the active authoring mode. Never maintain independently editable copies of the full script.

## 1. Establish the adaptation boundary

- Confirm the agreed source edition and entire scope; do not silently replace the full novel with a synopsis or opening chapter.
- Identify essential causes, character decisions, relationships, voices, motifs, unresolved questions, and the ending's actual form.
- Read the player's role and adaptation freedom from current direction; refer consequential conflicts to the director.
- Keep a fixed protagonist's particular motives and limitations. Do not turn them into an unrestricted player avatar by default.
- Treat a linear kinetic novel as a valid complete design. Add branches only when the intended experience justifies them.
- Do not invent an ending to close an unfinished source or force a closed answer onto an intentionally open ending.

Record major adaptation decisions in `direction/adaptation.md`, with source evidence, alternatives, costs, and verification.
This document explains the script; it must not become a second authoritative copy of its dialogue or control flow.

## 2. Map every source unit before deciding what to omit

1. Include all extracted units: events, dialogue, description, repetition, epigraphs, footnotes, and meaningful formal features.
2. Plan source-to-scene relationships across the whole work, including long-distance setup, payoff, and reinterpretation.
3. Use the contract's coverage statuses: `pending`, `retained`, `adapted`, `transferred`, `merged`, `moved`, or `omitted`.
4. Give every non-pending unit a specific `rationale`; require valid `scene_ids` except for a justified omission.
5. Keep `reviewed: false` until the actual treatment has been checked against the source and its context.
6. Identify adaptation additions in scene purpose or design notes, with their function and effect on interpretation.

An outline is not a completed adaptation. Keep units pending while their actual treatment remains unwritten.
Do not mark every unit omitted, repeat one rationale throughout, or preserve IDs while replacing their substance with summary.
Merge when an actual combined scene carries the units' functions; retain all relevant source references.
Source coverage establishes accountability, not a duty to preserve every word unchanged.
Apply the source editorial review's resolved treatments to actual script or annotation locations and keep their source links. Preserve the immutable original; do not silently copy known defects or replace unresolved readings with a guess. A faithfully retained passage still needs contextual editorial review.

## 3. Build the whole-work scene structure

Define scenes around changes in goals, relationships, knowledge, time, attention, or emotional movement, rather than a fixed word count.
Plan the full route structure and ending first; calibrate the writing on ordinary and difficult passages, then draft in manageable batches.
Maintain stable character, scene, beat, and choice IDs. Do not renumber accepted content merely to restore sequential names.
For each scene, supply source references, purpose, entry assumptions, exit changes, and the four information layers.
Track motifs and unresolved promises across scene boundaries; a locally polished scene can still break the whole work.

In `scene-json` mode, edit `script/scenes.json` using only the current contract:
- Merge [portrayal decisions](../vn-direct-project/references/project-contract.md#character-fields) from character design. Include significant visible non-speakers and respect identity boundaries. Reconcile later asset IDs through the same owner.
- Declare `characters` and `variables`; include valid `source_units`, `purpose`, `knowledge`, and `beats` per scene.
- Use `say` with a character ID or a null speaker for text, and supported beat types for actual actions.
- Keep `choice` as the final beat of its scene; give each option a valid target and compatible conditions/effects.
- Set `next` and `ending` deliberately. Never flag an arbitrary stopping point as an ending to satisfy validation.
- Put editorial intent in supported `design`, `staging`, or `timing` notes; these notes do not implement effects.

Identify consequential speech, revelation, silence, and physical-action beats separately enough for Ren'Py staging to trigger them at their intended reading point. A pause after an utterance must remain distinguishable from silence during that utterance; avoid using arbitrary pagination as the timing specification. Preserve fluent reading rather than adding a mandatory click for every cue.

Preserve speaker attribution as authored data even when retaining first-person narration or a book-like layout. Distinguish the narrator, the quoted speaker, the listener, and the name or role the player may currently know. Use native characters or equivalent presentation metadata where the structured vocabulary is insufficient; do not flatten every exchange into anonymous text for convenience. Mixed narration and quotation may remain intact, with a suitable attribution cue. Genuine source uncertainty remains unknown. Carry this distinction into history and resume behavior without exposing concealed identities.

The full `script` gate requires the whole initial script and checked coverage, not just a scene graph or polished sample.
Later playable trials may reopen the script; script completion does not prohibit revision.

## 4. Adapt prose at the level of its function

For each passage, consider retaining narration, preserving dialogue, showing action, using sound, relocating, merging, or omitting.
Compare what each treatment gains and loses before writing it into the authoritative script.

- Preserve narration when it carries syntax, irony, thought, free indirect discourse, distance, or unreliability.
- Do not remove description merely because an illustration depicts the same object; the narrator's attitude may remain essential.
- Keep purposeful ornament, repetition, coarseness, hesitation, or difficult syntax when it belongs to the work.
- Do not apply generic simplification or anti-AI prose rules over source evidence.
- Give display breaks a semantic or performative reason; do not force every sentence into a separate click.
- Add actions or reactions only with a plausible basis, marking consequential inventions and preserving intended ambiguity.
- Maintain distinct speech in each relationship and story stage; avoid making every character eloquent, explanatory, and emotionally explicit.

Write to the actual performance plan. Sparse art, voice acting, and dense visual direction can support different textual choices.
If the medium cannot yet carry an intended effect, keep the need visible rather than silently flattening the passage.

## 5. Make information and choice consistent

Use `knowledge.world`, `knowledge.characters`, `knowledge.player`, and `knowledge.presentation` for scene-level constraints.
These descriptive fields do not execute runtime restrictions: connect required behavior to supported variables and conditions, or request native implementation.
Check every statement against who can know it, when they learned it, and whether their belief may be mistaken.
Include portraits, speaker names, sound cues, logs, codices, and alternative text in reveal-order decisions.

For each choice, establish the player's understandable intention, what the protagonist actually does, the response, and later effects.
An expressive choice can rejoin a common route if the response is credible; do not equate only different endings with consequence.
If a choice deliberately conveys powerlessness, test that effect in context rather than using it to excuse arbitrary responses.
Check rejoining branches for incompatible facts, emotions, possessions, promises, and relationships.
Do not punish a reasonable reading of an option with an unexpectedly different tone unless the work deliberately requires that discrepancy.

## 6. Respect the authoring boundary

When a justified design needs NVL, dynamic speaker identity, layered animation, or unsupported interaction, describe the concrete requirement to the director.
Do not approximate it with silent omissions or code embedded in literal dialogue.
For migration within the required Ren'Py engine, follow the shared snapshot, `renpy-native`, `native_scene_map`, and stable-ID procedure. A custom HTML reader cannot replace the authoritative Ren'Py adaptation.
In native mode, edit only the registered authoritative files assigned to this task; keep scene JSON as an index.
Stop generated-script overwrites after migration. Preserve coverage and mapping through the change.
Record native control-flow and save-state checks still needed; JSON checks alone cannot establish their correctness.

## 7. Review, integrate, and propagate revisions

1. Compare each finished scene with its source units, preceding setup, and following consequences.
2. Review character motives and voices, retained ambiguity, tonal changes, and the functions of removed material.
3. Check coverage references and state structure using the installed project helper's actual `--help` and `check` command.
4. Record editorial findings in `qa/script-editorial-review.md` with scene/beat IDs, evidence, severity, and an actionable correction.
5. Request independent literary review through the director; bind formal review records to the current snapshot and actual scope.
6. Register source → scene and scene → downstream dependencies, including later scenes, voice, subtitles, timing, localization, and reviews.
7. After a substantive change, invalidate affected approvals and recheck them; retain unrelated accepted work.

Never report playthrough, spoken performance, or engine execution as verified from reading script files alone.
Do not mark a task done while its integrated authoritative content, coverage, or required review is absent.

## Required handoff and return paths

Hand off the authoritative script, complete coverage, adaptation decisions, relevant dependency changes, and real editorial findings.
Return factual or interpretive disputes to source analysis; unclear player authority to experience design; unavailable expression to directing/engineering.
If a new visual or audio treatment damages voice or reveal order, revise the earliest responsible decision rather than patching around it with exposition.
Continue after the applicable internal gate passes; ordinary drafting and editorial decisions do not require repeated user approval.
