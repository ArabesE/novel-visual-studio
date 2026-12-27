# Audio design and acceptance

## What a sound cue must answer

Use the shared contract's fields for executable data. Preserve additional intentions as direction until the engine implements them.

| Question | Required meaning |
| --- | --- |
| Function | Establish place, develop a relationship, identify an action, express perception, or give operational feedback |
| Trigger | Exact semantic beat and implemented Ren'Py event: scene entry, text reveal, completed speech, character action, choice confirmation, or state change |
| Exit | Departure, the next cue, voice completion, skipping, or a defined story event |
| Duration | One-shot, loop, or sustain until an event; consider prolonged reading |
| Transition | Fade, cut, preserved tail, or musical transition, including interaction with spoken emphasis |
| Concurrency | Priority and level relationships between score, ambience, effects, and voice |
| Restoration | State to reconstruct after save/load or rollback, and transient effects that should not replay |
| Evidence | Actual asset or Ren'Py synthesis implementation, listening method and observations, representative passage, discovered problems, and verified fixes |

## Spot the complete dramatic arc

Use the authoritative scenes to identify opportunities for score, diegetic music, location ambience, discrete actions, and meaningful silence. Include the opening, long ordinary exchanges, relationship or knowledge changes, decisive actions, and aftermath. Music need not be mentioned in the prose to serve an adaptation; a diegetic tune alone does not decide the work's scoring needs. Similarly, an ambience bed does not perform the function of a discrete action cue.

Keep the resulting cue plan in `direction/audio-direction.md`, linked to the scene production pass. For each consequential absence, distinguish a supported omission from an unproduced cue. If a passage feels empty or a climax lacks force, audition a plausible scored/effect-supported version against the existing treatment in context. Judge their attention, tension, comprehension, and relationship to the prose. A rationale written before audition remains a hypothesis, including claims that a sound would overexplain the work. Preserve genuine ambiguities: do not choose a specific bell, voice, or cause when the source deliberately leaves it uncertain.

## Choose a source for each cue

Preserve approved work and follow specific user instructions. For new instrumental score, ambience and effects, use [OpenAI Sound](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex) first when available and suitable. No trial render is required to justify another source. Examples include a supplied theme, authentic location audio, licensed Foley, a precisely timed procedural click or an established composition session with editable parts. Use another generative model only on explicit request. If Sound is unavailable before submission, use a suitable permitted route unless the user requires Sound exclusively. Escalate a worker-only access gap to the director first.

### Produce with Sound

1. Read the installed Sound skill and live tool instructions. Use the host's `generate_audio` for new non-speech clips. Choose a real cue from the representative scene for the first production pass. Give `caption.description` and `seconds` within current limits. Describe original music by dramatic function, pulse, instruments, dynamics, development and the desired entrance, loop or ending. For effects specify material, motion, distance, timing and decay. Give ambience a place, perspective and variation.
2. Separate sounds that must respond independently. For example, let rain loop while a reader lingers. Request the latch alone with its natural tail and trigger it when the door opens. Keep the score independently controllable. Use timed sections only for events fixed within a clip. Listen for unintended voices, extra impacts and changes of acoustic space.
3. Check existing receipts before submitting a take once. Follow Sound's current status, recovery and revision rules. Never duplicate an uncertain job, replace a failed submission with a new render, or switch tools to work around a block. If a completed take cannot be saved, follow Sound's file recovery instructions. Never generate a substitute for a missing download. Continue independent cues and editing where permitted.
4. Keep the original WAV and its matching signed `.dat` together in private working storage outside the project tree. Keep task IDs, signed links, raw receipts and continuation data there. Check the handoff and build for accidental inclusion. Use local cue IDs for handoffs. For a continuation, follow the installed skill's duration rules, use the matching state with `extend_audio` and append only an explicitly labeled extension. An ordinary audio file cannot supply this state.
5. Import a working copy of the WAV into the project for editing. Check actual onset, sustain, loop joins, transitions and tails by ear, then audition the exported mix in Ren'Py at different reading speeds. Record source, edits and export lineage in the existing registry. Retain usable sources for rebuilding without a live generation service. Never assume isolated stems, editable notes or a seamless loop from a render.

## Produce through an editable sound workflow

Choose operations and actual capabilities before choosing software. The following are production routes, not required brands, subscriptions, or promises that a desktop editor is available.

| Material | Production chain | Recoverable inputs |
| --- | --- | --- |
| Original score | Read scene context; define motif/texture and development; generate or compose and arrange the cue; mix; prepare entry/loop/exit and dramatic variants; audition in Ren'Py | Original render and edit recipe, actual session or synthesis source when used, MIDI when used, licensed instrument/sample dependencies, available stems and export settings |
| Licensed music | Select by scene function; verify permitted editing/use; trim or arrange allowed sections; make usable transitions; audition through slow and fast reading | Source/license, non-destructive edit decisions or project, actual exports; do not imply access to missing stems |
| Ambience | Generate, select or record a specific place; edit identifiable near/far elements; shape space and movement; make a sustainable bed with useful variation | Raw/authorized sources, edits, layer relationships and loop/tail settings |
| Action effect | Identify material, contact, motion and listening perspective; generate, select, record or synthesize the sound; edit and layer attack/body/tail as useful; place at the semantic event | Source and rights, edit/mix recipe, variants when repeated action requires them, exact cue mapping |

Digital synthesis is a legitimate instrument and can produce a complete score. Judge its phrasing, texture, development, transitions, and dramatic use through actual listening. A few oscillators or filtered-noise loops should not be accepted simply because they are original and non-silent. If the result cannot support the chosen direction, revise the arrangement, source quality, editing method, or acquisition route; preserve the unmet need when no viable route exists.

Retain separate editable layers where the production provides them. Distinguish score, environment and transient effects so the engine can change one without unintentionally silencing another. Premixed perspective variants can be useful, but record that choice and verify transitions between them. Match user-facing mixer labels to what they control. Avoid introducing channels or sliders without corresponding sound or a reader need.

Temporary tracks and effects can reveal a scene's needs before final production. Keep them visibly registered as temporary and replace or clear them before acceptance. Spend the representative audition on sustained reading and an actual change of dramatic state; an isolated sound preview cannot prove that either works. The [documented production cases](../../vn-direct-project/references/research-foundations.md) show composition, arrangement, stem export and Foley workflows used by creators, with their evidence limits.

## Decide voice coverage deliberately

Assess the work's verbal performance, intended reading mode, and achievable quality before choosing full, partial, or no voice acting.
For partial voice, define coverage by a meaningful rule such as a narrative layer or complete section.
If a service cannot sustain characterization, pronunciation, or consistency, validate alternatives and then report the specific remaining gap.
Generic speech added to every line does not establish successful voice direction.
A low-cost production can focus on precise music, environmental detail, silence, and reading rhythm when that approach fits the work.
A production with extensive voice or original music must budget for direction, editing, pronunciation fixes, scene integration, and revisions as well as recording.

## Situations that need focused listening

- A track looping for a long reading interval, especially when its emotion is intense.
- Several characters speaking consecutively, with compatible levels, recording character, and emotional context.
- Rapid skipping and rollback, including overlapping tails and duplicate cues.
- Headphones, small speakers, mono output, and low volume where available, with essential information still accessible.
- Music entering or leaving inside a sentence, changing its emphasis or interrupting comprehension.
- Sound implying identity, danger, or an environment before the narrative permits that knowledge.

Record what was actually heard and how it relates to the intended scene. Signal levels can detect clipping or silence but cannot establish whether a bell sounds credible, a repeated texture becomes tiring, or a pause lands after the relevant words. Exercise those passages in manual, auto, skip, and load conditions. If no listening-capable workflow is available, retain technical results and leave perceptual acceptance unverified; a deliberately silent design must have its own work-specific basis and `silent_experience_inspection` evidence.

## Research entry points

- [Witch on the Holy Night composer interview](https://www.siliconera.com/interview-witch-on-the-holy-night-lead-composer-talks-about-its-soundtrack/): investigate shared motifs and compositional direction before individual tracks.
- [The House in Fata Morgana creator interview](https://www.moguragames.com/novectacle_interview/): investigate differences between chapters and the relationship between sung voices and written language.
- [A Summer's End music development notes](https://www.asummersend.com/blog/music): investigate deliberate period evocation while distinguishing inspiration from permission to use an existing recording.

Treat these as choices made for particular works, not requirements for a language, voice style, genre, or track count.
