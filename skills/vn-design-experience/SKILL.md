---
name: vn-design-experience
description: Derive player participation, interaction, reading rhythm, navigation, and accessibility from a novel's specific goals. Use for experience direction, choice and state design, interface behavior, title-to-ending flow, device adaptation, or revisions prompted by confusion, fatigue, interruption, or unintended disclosure.
---

# Design the player experience

Design what the player does, perceives, understands, and controls through the entire work.
Reuse dependable reading infrastructure while deriving artistic presentation and participation from this source.
Use the project's game language and supported devices, not the language or environment of these instructions.
Implement the resulting experience in Ren'Py; any browser target must use an actual Ren'Py web build. Do not choose a custom HTML reader to simplify a demanding interaction or avoid the required engine.

## Read in this order

1. Read the shared [project contract](../vn-direct-project/references/project-contract.md) and current [quality gates](../vn-direct-project/references/quality-gates.md).
2. Read `project.json`, the assigned task, relevant dependencies, and unresolved experience findings.
3. Read source analysis, characters, information boundaries, creative direction, and production constraints under `direction/`.
4. Inspect the actual source passages supporting proposed interactions and the current authoritative scenes.
5. Check `authoring_mode`, declared targets, available runtime capabilities, and whether trials already exist.
6. Consult [interaction and reading](references/interaction-and-reading.md) when comparing mechanisms, arranging reading controls, or planning evaluation.

If a global premise lacks source support, return that decision to analysis or directing; continue independent usability work.
Write `direction/experience-design.md` as the experience specification, not a second executable script.
Respect task ownership. Submit changes to shared scene/state files for their serial owner unless this task explicitly owns them.

Give [interface design](../vn-design-interface/SKILL.md) the reader's role, task flows, focus and recovery behavior, constraints and real text. Compare their working proposals against those tasks. Own behavior and usability. They own screen art, layout and presentation files.

## 1. Define the player's position

Describe who the player is in relation to the work and what participation should accomplish.
Possible roles include witnessing, inhabiting, interpreting, investigating, accompanying, or changing events; do not force the work into a menu of roles.
State what the player may influence, what remains fixed, and why those boundaries serve the novel.
Separate the player's real knowledge and preferences from a protagonist's knowledge, obligations, and established personality.
Identify what the player should understand before a consequential decision.

A linear work can offer substantial participation through attention, interpretation, reading rhythm, and presence.
Do not add branches, romance routes, puzzles, inventory, or resource meters merely to make the result appear game-like.
Conversely, do not remove justified demanding, noisy, rapid, or complex interaction to impose a uniformly quiet experience.

## 2. Connect each interaction to evidence

For every consequential mechanic, record evidence → interpretation → intended experience → behavior → verification.
State the action's effect on story, expression, knowledge, attention, pacing, or embodiment.
Try materially different plausible treatments on the same representative passage when a consequential choice remains uncertain. Compare actual interaction or scene trials and observed results; changing only a palette or writing alternative descriptions is insufficient. Keep a successful treatment when evidence supports it, without forced rework or a minimum production duration.
Estimate repetition, input burden, content variation, state complexity, and testing cost.
Retain an activity only while it continues to contribute to the intended experience.

For choice-based scenes:
- Make option text convey the intended act or attitude sufficiently to support an informed choice.
- Give expressive options a credible response even when routes later converge.
- Keep causally important consequences consistent without revealing every future outcome in the interface.
- Distinguish an intentionally constrained character from arbitrary control removal.
- Check whether visible rewards encourage behavior contrary to the intended role or relationship.

Use state variables only for distinctions the work requires. Do not impose a universal approval, morality, personality, or sanity model.

## 3. Specify behavior within the active authoring mode

Define relevant player actions, prerequisites, observable responses, persistence, and exits.
In `scene-json` mode, use the contract's declared variables and supported choice conditions/effects for executable behavior.
Keep scene `knowledge` descriptive; a sentence saying that information is hidden does not implement a restriction.
For behavior beyond the schema, give the engine owner an explicit requirement and acceptance case.
If necessary, ask the director to perform the documented `renpy-native` migration, preserving IDs and source mappings.
Never hide executable logic in dialogue, decorative notes, or a second scene file.

Specify what happens when choices are unavailable, a player changes input device, a screen is reopened, or a session resumes.
Avoid invisible prerequisites or disabled controls whose meaning the player cannot reasonably infer, unless that uncertainty has an intentional role.

## 4. Design text and performance together

Choose paragraph, page, dialogue-box, document, chat, or other presentation from how the text works.
Retain long passages when their syntax and rhythm matter; avoid a mandatory line length or prose/dialogue ratio.
Assign display breaks and pauses to meaningful beats, while accounting for the cost of each manual advance.
Distinguish text reveal, sentence completion, voice completion, animation, and the next player input.
Give instant reveal, fast advance, slow reading, and auto mode coherent behavior.

Check that:
- Fast clicking does not stack effects, skip newly revealed information, or leave characters in the wrong pose.
- Slow reading does not exhaust a music loop, strand an animation, or force critical text off screen.
- Auto advance accounts for the actual text and voice; players can pause or regain manual control.
- Necessary waits have an expressive purpose and a workable alternative when timing is inaccessible.
- Changes of layout do not interrupt reading or require the player to relearn basic controls without cause.

Record timing intent in the experience specification; later staging must implement and test it in the actual runtime.

Treat every claimed interface capability as an implementation commitment with an acceptance check. Live engine-rendered text does not automatically support text selection or clipboard copying. Scope those features explicitly when useful; do not casually promise browser-like behavior in a native reading surface.

## 5. Cover entry, interruption, ending, and return

Design the experience beyond ordinary story scenes:
- First launch, title presentation, start/continue, and access to important reading/audio settings.
- Chapter boundaries, pauses, save points, window focus changes, and device suspension.
- Returning after a gap, with any recap restricted to information already obtained.
- The ending's final text, image, sound tail, credits, and return to navigation.
- Replay, galleries, chapter access, and notifications, where justified by the work.

Ensure ending flow does not abruptly erase a deliberate emotional finish.
Avoid mandatory unlock pop-ups, collection tasks, or menu transitions that repeatedly interrupt the intended experience.
Treat the lifecycle as an authored part of the work rather than inheriting the engine's default emotional rhythm.

## 6. Provide dependable reading and access

Specify expected behavior for text speed, instant reveal, auto mode, pause, history, saves, and read-text skipping.
Distinguish history, rollback, and changing a prior decision; restrictions need a concrete purpose and reliable reading/recovery alternatives.
Define what a save restores and how the player recognizes its point. Coordinate version compatibility with the engine owner.
Stop read-text skipping at new content and meaningful decisions according to the project's actual seen-state logic.

Design accessibility alongside presentation:
- Validate fonts, size, line width, contrast, punctuation, and required language glyphs in the actual layout.
- Provide reachable controls, visible focus, understandable prompts, and practical target sizes for declared inputs.
- Separate relevant audio channels; represent important non-speech information through an appropriate equivalent channel.
- Support reduced motion or flashing while preserving narrative information.
- Supply necessary screen-reader names and descriptions without exposing future identities or events.
- Keep translations editable and test text expansion, fonts, and reading order for supported languages.

Declare supported targets honestly. Distinguish a narrow desktop viewport, an emulator, and an actual phone or tablet; each provides different evidence. Test the central reading task at the smallest declared size. A layout that fits can still make comparison, annotation, or navigation impractical.
Preserve artistic character through alternatives; do not assume accessibility requires one neutral visual style.

## 7. Plan and perform experience checks

Create `qa/experience-checks.md` with scenarios, expected behavior, actual observation, evidence, and verification status.
Before a runtime exists, mark cases as planned or unverified. Do not fabricate successful execution.
Select ordinary sustained reading and the highest-risk scenes, not only the easiest or prettiest opening.

Include cases for first entry, fast/slow/manual/auto reading, history, misclick recovery, saving/loading, interruption, enlarged text, muted audio, and relevant alternative inputs.
For constrained choices or complex states, test relevant incoming histories and what the player can infer from the displayed information.
Exercise each defining interaction as a task: locate the relevant passages or objects, compare or annotate them when promised, retain context, and return to reading. Observe input and memory burden at declared sizes; two visible panels or absence of overflow alone cannot establish usefulness. Record `core_interaction_testing` observations with the actual environment under the shared review contract.
Inspect spoilers in names, codices, chapter titles, save thumbnails, galleries, notifications, and alternative text.
Run extended continuous reading when a playable build exists; record where attention, comprehension, or comfort fails and why.

Use independent reviewers to compare observed understanding with source and design intent.
Agent walkthroughs do not establish human emotional impact or a player success rate; keep real human feedback separate.
When formal reviews are warranted, use the contract's actual scope, reviewer type, snapshot, and evidence paths.

## Completion and return paths

Hand off experience design, justified interaction decisions, executable change proposals, and checks with truthful status.
A design review can pass before implementation; runtime and accessibility claims still require observing the implemented behavior.
Return unclear character authority to adaptation, missing context to analysis, expression failures to directing, and broken controls to engineering.
Invalidate affected state, staging, layout, localization, or review dependencies after revisions.
Proceed after applicable internal gates pass; ask the user only for unresolved choices that materially change agreed scope, cost, or authorization.
