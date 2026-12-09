# Scene direction and playback checks

## The minimum useful scene-direction record

Use the shared contract as the data specification. Do not create another authoritative screenplay.

- Source and purpose: source units, adaptation reasoning, and the change from scene entry to exit.
- Information: what the player and each character know, misunderstand, or must not see yet.
- Beats: text, action, response, pause, revelation, and transition.
- Space: positions, gaze targets, relative scale, contacted objects, and entry or exit direction.
- Performance: speaking intention, visible behavior, concealed feelings, and listener reactions.
- Audiovisual cues: semantic beat, executable Ren'Py trigger, duration, exit, final state, asset references, and sound relationships.
- Interaction: available actions, comprehensibility, exit behavior, and state effects.
- Verification: entry states, reading conditions, actual playback, defects, and repairs.

## Scene production pass: identify what must actually be made

Before large asset batches, rehearse the whole-work scene architecture with rough assets and actual text. In `direction/stage-direction.md`, keep compact rows for consequential events and recurring performance problems, keyed to the authoritative scene/beat IDs. Include ordinary exchanges and their changes of attention; do not create a row for every click. This handoff points to the authoritative script and asset/cue records, and never becomes a second independently edited screenplay.

| Field | Production decision |
| --- | --- |
| Attribution | Narrator/quoted speaker, listener, and currently permitted visible name or role |
| State change | Actor and important object before the beat, action, and observable resulting state |
| Presentation | Background plus performance assets, event CG/variant, object insert, camera/cut, or explicit offscreen treatment |
| Sound | Score/ambience/action cue or intentional absence, with the audio-plan cue ID and exact event boundary |
| Resources | Approved reusable material, missing pose/prop/variant/sound, owner, and next concrete production operation |
| Proof | Required focal detail, playable passage, comparison question, and relevant reading/layout conditions |

Trace consequential objects from introduction through handling and payoff. Distinguish literal events from memories, metaphors, and uncertainty; do not illustrate a hypothetical event as a fact. Decide which ordinary details need emphasis from their narrative function. A list of possessions does not require a sound for every noun, but a causally important object cannot quietly disappear from the production plan.

For an irreversible action, stage its preparation, occurrence, and aftermath at their actual text boundaries. Use a pose or CG variant, an object/hand insert, a cut, a sound, a reaction, or another specific treatment suited to the work. An offscreen treatment still needs a perceptible event boundary and coherent resulting state. Check that a pre-action image does not remain as the apparent present after the text says the action has finished. A later symbolic image cannot automatically repair a contradictory held frame.

For sustained dialogue, identify the active speaker and listening focus independently. It is valid to show a listener while someone else speaks; the player must still be able to attribute the line. Use names/roles, portraits, staging, or another tested cue. Test short answers, nested quotation, a new chapter, history, and return from a save without first explaining who is speaking. Preserve deliberate uncertainty about identity rather than confusing it with accidental attribution loss.

In native authoring, the scene JSON index may legitimately omit executable beats. Locate these states and cues in the registered `.rpy` authority; do not mistake an empty index for absent implementation, or a detailed prose direction document for implemented performance.

## Treat presentation as information

An image adds facts the prose may leave unspecified. Gaze, a closed door, a background object, a stain, or a name box can reveal too much.
For unreliable narration, memory, or hallucination, identify whose perception the image represents.
Use occlusion, partial views, or space for text where needed to retain ambiguity.
Check the player's intended knowledge at this point instead of relying on the production team's knowledge of the ending.

## Anchor a cue to the moment it means

Distinguish page entry, text reveal, completed speech, player advance, and a character's physical action. Specify the intended event, then implement it using supported Ren'Py statements, text behavior, callbacks, or native scene modules appropriate to the installed version. Descriptive notes are rehearsal instructions until that implementation exists.

For example, a long utterance followed by silence may need an interaction boundary or a deliberate reveal cue before the ambience stops. Muting the entire page changes the preceding utterance too. Compare the rendered alternatives in context and choose the intended effect. Apply the same reasoning to a reaction before a confession, an object revealed midway through a sentence, or motion that must finish before its consequence becomes visible.

For each such cue, replay manual reading, auto mode, skipping, and load near the trigger. Verify ordering, cancellation, restoration, and the meaning the player actually receives. Allow still images and uninterrupted prose when they succeed; adding more cues is not the goal.

## State and playback

| Behavior | Required result |
| --- | --- |
| Ordinary entry | Correct initialization of characters, camera, text, audio, and story state |
| Rapid input | No animation backlog or lost essential text; correct final state |
| Slow reading | Sustainable loops and no meaningless repeated action |
| Automatic advance | Text and voice can complete; user settings apply |
| Read-text skipping | Stops for unread material and choices according to policy; no double execution |
| Rollback | Correct restoration of story variables, visible assets, and audio |
| History replay | Only permitted content replays; no story or unlock side effects |
| Save/load | Reconstructible scene state without leftover tracks or misplaced cameras |
| Chapter or route navigation | Valid entry state without reliance on incidental old variables |
| Reduced motion | Preserved action outcomes and narrative information without motion-only clues |

## Judge continuous reading

An appealing scene can become repetitive, tiring, or tonally disruptive across a long work. Inspect its preceding and following context.
Give ordinary scenes a complete baseline: correct characters, suitable text layout, coherent space, and intentional sound.
Invest additional production where narrative value calls for it.
Translate vague feedback such as "boring," "abrupt," or "confusing" into a specific cause: missing information, unclear motivation, text rhythm, staging timing, input burden, or asset failure.
Repair that cause and examine the same passage again. Do not automatically prescribe more motion, illustrations, or choices.

## Production research entry points

- [Scarlet Hollow and Slay the Princess creator interview](https://thelodgge.com/2023/12/slay-the-princess-a-conversation-with-black-tabby-games-abby-howard-and-tony-howard-arias/): investigate scene-specific gaze, listener responses, and interaction with the environment.
- [Necrobarista writer's postmortem](https://blog.damonreece.com/five-years-later-necrobarista-postmortem/): investigate revision costs from difficult-to-edit direction and the effect of imposed gameplay on reading pace.
- [Florence production interview](https://www.acmi.net.au/stories-and-ideas/sam-crisp-florence/): investigate how interaction and narrative feeling can develop together, when the current adaptation has a reason to use that principle.
