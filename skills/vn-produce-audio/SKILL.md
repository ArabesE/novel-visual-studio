---
name: vn-produce-audio
description: Design, produce, and verify actual music, ambience, effects, and optional voice performances for a novel adaptation. Use for a work's sound language, cue plan, voice direction, audio production, or repairs to loops, mixing, pronunciation, reading-speed behavior, and missing resources. Silence and omitted voice acting require a work-specific rationale.
---

# Produce sound that serves the work

## Read first

- Read the shared [project contract](../vn-direct-project/references/project-contract.md) and [quality gates](../vn-direct-project/references/quality-gates.md).
- Read `project.json`, source analysis, character performance, visual direction, authoritative scenes, the asset registry, and related defects.
- Use [audio design and acceptance](references/audio-production.md) when defining music, voice coverage, cue behavior, or listening checks.
- For tool parameters, licenses, audio formats, and language support, consult actual capabilities and current official documentation.

## Choose the audio source

Prefer OpenAI Sound (`audiogen:generate-audio`) for new original instrumental music, ambience and discrete effects, including interface cues. Apply this per cue. Honor the user's choice, established production workflow and suitable existing assets. Follow [source selection and Sound production](references/audio-production.md#choose-a-source-for-each-cue) before rendering. This preference leaves voice casting and intentional silence unchanged.

## Establish what can actually be delivered

1. Check available music, effect, and speech creation or editing, recording treatment, mixing, export, and listening capabilities.
2. Record separately whether a workflow can create files, edit them, play them in the required Ren'Py engine, and support actual listening review. Prove that receiving/listening path during the slice, before scaling production; follow the capability probe in [production decisions](../vn-direct-project/references/production-decisions.md).
3. Use connected services and available libraries only; do not promise access to an unconnected model, recording service, or performer.
4. Record the real license and permitted project use of third-party music, effects, sample libraries, and voice resources.
5. For a named person's voice or voice cloning, verify the relevant authorization; a reference actor is not automatically an available voice asset.
6. When generation is unavailable, consider permitted existing material or authorized recordings. Prompts and track lists remain preparation, not completed audio.
7. If available alternatives cannot meet the work's needs, register the precise gap and coordinate with the project director while continuing independent work.
8. Justify silence, no voice acting, or partial voice acting through the work and reading experience. Do not use those decisions to conceal missing production.
9. Record the actual design as `audio_mode: "sound" | "silent"` in `project.json`, and honor `required_audio` and recorded commitments. Initialization leaves the mode unset; choose and document it before audio acceptance. Any used sound requires listening even if it was optional. A silent declaration cannot override required sound or existing playback. Changes require an explicit justified project decision, not a convenient status edit.

Procedural sound is valid production. Render it to registered Ren'Py-compatible assets and retain synthesis inputs as editing sources, or implement and verify a justified live synthesis module inside Ren'Py. A standalone browser audio demo does not verify sound in the actual Ren'Py game, including its web build.

## 1. Define the work's sound language

1. Analyze place, period, character, narrative distance, emotional development, and meaningful sound imagery in the source.
2. Distinguish diegetic sound, score, interface feedback, spoken dialogue, and narration.
3. Establish motifs and their transformation where useful for characters, relationships, places, or recurring images; avoid assembling unrelated tracks by emotion labels alone.
4. Define how timbre, density, pulse, melody, spatial character, noise, and silence support reading.
5. Identify passages that need space, no music, a sustained tail, a sudden stop, or an unreliable sound source, with narrative reasons.
6. Compare sound and visual treatments in the same passage, checking whether they overemphasize emotion or reveal the wrong information.
7. Research specific instruments, eras, dialects, environments, or performances when needed. Distinguish study references from distributable resources.
8. Record the rules, voice coverage, available capabilities, and tradeoffs in `direction/audio-direction.md`.

## 2. Plan cues and resources across the complete work

1. Spot music, ambience, action effects, interface feedback, and voice opportunities across all scenes, linked to stable scene and beat IDs. Include dramatic scoring beyond sounds literally named in the prose, and follow the [arc and production workflow](references/audio-production.md). Evaluate sustained ordinary reading and pivotal object/action beats alongside conspicuous sound descriptions.
2. Specify each cue's function, trigger, exit condition, loop behavior, transitions, and relationship to concurrent sound.
3. Bind triggers to semantic beats and actual Ren'Py interaction or reveal events. Distinguish a cue before, during, or after speech; do not substitute the containing page's entry for that event. Use absolute time only for deliberately timed sequences.
4. Design sustainable playback for slow readers, interruptible transitions for fast reading and skipping, and restorable state for saved games.
5. Prepare usable entrances, endings, loops, or transitions for important musical changes; avoid restarting a track on every click.
6. Record the chosen source in the existing cue plan. When another route serves the cue better, briefly explain the reason. Retain the actual audio and editing inputs.
7. Set scope from the work; do not impose a minimum number of tracks, effects, voiced lines, or minutes of music.
8. Keep unstable dialogue linked to recording dependencies. Validate representative performances before expanding long-form voice production.
9. Coordinate ownership before editing shared scenes, registry, tasks, or dependencies.

## 3. Produce music, ambience, and effects

1. Complete representative audio through a real composition/acquisition, editing, arrangement and mixing workflow; preserve the inputs actually available. Test timbre, motif or texture, and their relationship with reading in an actual scene. Rendering a valid waveform alone cannot settle the production choice.
2. Extend the accepted direction through tracks and variants, preserving recognizable development across times and relationships.
3. Produce usable loops, tails, and transitions. Inspect seams, abrupt truncation, and fatigue from extended repetition.
4. Give ambience the place's distinctive characteristics, including distance, interiors, exteriors, occlusion, weather, and time.
5. Identify each effect's actual source and meaningful timing. Avoid loud feedback simply because a screen element is clickable.
6. Balance frequency and loudness relationships so sustained music does not mask voice, significant effects, or concentration on text.
7. Listen on relevant target devices when available. If only technical measurements were possible, keep perceptual review unverified.

## 4. Produce character voices and performances

1. Derive voice direction from identity, language, relationships, and narrative tone; distinguish dialogue, inner speech, narration, and unreliable voices.
2. Audition ordinary speech, conflict, concealed emotion, and longer sentences from actual scenes. One greeting cannot establish a voice for the whole work.
3. Provide context, addressee, intention, suppressed feelings, and pronunciation for each line; avoid directing every performance through a generic emotion label.
4. Maintain pronunciation guidance for names, places, foreign terms, numbers, and unusual readings across chapters.
5. Connect audio to stable line or beat IDs and text versions. Record replacement reasons; do not use unstable line numbers as identity.
6. Check omissions, substitutions, added words, pauses, noise, emphasis, emotional continuity, and distinguishability between characters.
7. Apply an explicit and consistent partial-voice rule. Random gaps caused by missing resources must remain production defects.
8. Preserve necessary information in captions and history; essential meaning must not depend solely on vocal timbre or stereo position.

## 5. Verify real files, mixing, and playback

1. Save actual usable files and inspect decoding, duration, sample characteristics, format compatibility, accidental silence, and clipping.
2. Register `id/kind/path/status`. Before `approved`, record the actual `sha256`, `provenance.method/detail`, and `rights.status: cleared` with its concrete `basis`.
3. Preserve useful editing sources, cue decisions, pronunciation records, text versions, and asset dependencies.
4. In the engine, verify channel routing, useful independent control of concurrent music, ambience, effects and voice, and mute behavior. Labels must describe the sound actually controlled; document intentional premixing and avoid inert controls for absent categories.
5. Check prolonged reading, rapid advancement, autoplay, skipping, rollback, history replay, menu transitions, and save restoration.
6. Confirm that reentering scenes does not accumulate ambient layers or duplicate one-shot effects; old sounds must end or continue by explicit design.
7. Verify captions, effect descriptions where needed, voice completion waits, and user-adjustable reading pace.
8. Listen to intended audible output in representative integrated Ren'Py passages through an actual listening-capable workflow. Inspect timbre, repetition, performance, emotion, and the timing of meaningful silence. Decoding, waveform/RMS measurements, and code inspection establish technical properties only.
9. Record the actual listener, method, passages, observations, limitations, defects, and retests under the shared review contract. Use `audio_listening` only for actual listening; keep `waveform_analysis` separate. Do not invent hearing, human participation, or a perceptual pass from measurements.

## Deliverables and revision

- Deliver actual audio, useful editing sources, sound direction, cue specifications, pronunciation guidance, and registry changes through the designated owner.
- Integrate supported cues into authoritative scenes with `vn-stage-scenes`; do not create a competing story script.
- Keep detailed cue intentions distinct from executable behavior. Unsupported transitions or channel behavior need real engine implementation and validation.
- Invalidate affected dialogue audio when text changes and dependent assets when a voice, motif, or sound assumption changes.
- Return perceptual failures to sound direction or performance production, timing failures to integration, and unresolved rights to resource selection.
- Check sound coverage for all committed scenes and distinguish intentional silence from missing assets.
- Even an intentionally silent project needs the contract's audio review, its work-specific rationale, and an actual silent-experience check.
- If required audio or listening verification remains unavailable, continue independent work and identify the exact remaining check. Any handoff must remain an explicitly unverified candidate for that requirement; keep its task/review open and do not silently drop sound or claim audio acceptance.
