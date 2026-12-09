# Review and Evidence Protocol

## Contents

1. Review units and evidence ownership
2. Work and scene examination
3. Interaction, runtime, and accessibility
4. Defects and gate conclusions
5. Human feedback and revision

## 1. Review units and evidence ownership

Identify whether the object is direction, a vertical slice, a production batch, a whole-work candidate, or an update.
Use the shared gates and the current stage's real commitments. Early prototypes may contain declared placeholders; that permission does not extend to completed production.

Store records in `qa/reviews/`, execution logs in `qa/tool-runs/`, defects in `qa/defects.json`, and supporting reports under `qa/`.
Use the contract's exact fields and enum values rather than creating a competing validator. Complete the findings before calling `record-review`; the command records the supplied review without performing it.

| Record component | Required facts |
|---|---|
| Object | Actual `snapshot_id` and scene/asset/platform scope |
| Method | The shared method value plus the actual operation or perception: source reading, frame inspection, continuous scene, listening, static check, runtime exercise, or human playtest |
| Reviewer | Actual `reviewer.type` and identity; no invented tester counts |
| Inputs | Source locations, entry state, choice sequence, and necessary environment |
| Observation | Real results, including failure and uncertainty |
| Evidence | Existing nonempty logs, frames, audio locations, or raw feedback matching `evidence_sha256` |
| Conclusion | Supported requirements, exclusions with reasons, and unperformed checks |

Allowed kinds are `source/literary/design/visual/audio/accessibility/runtime/playthrough/human_playtest/release`.
Results are `pass/fail/unverified`; scope is `slice/full`. Use a human reviewer only for an actual human.
Register actual methods with repeatable `--method` and concrete observations with repeatable `--observed`; use the shared contract's method enum and per-kind requirements. In particular, `audio_listening` requires listening to used sound, while `silent_experience_inspection` applies to a genuinely silent design. `waveform_analysis` cannot satisfy listening. Preserve legitimate `fail` and `unverified` results rather than inventing an observation to satisfy the tool.
A real exclusion belongs in findings. The audio review remains required for an intentional no-audio design and must assess that experience. Confirm the explicit `project.json` setting `audio_mode: "sound" | "silent"` against the actual output before passing the review; missing settings in old projects require a supported decision, and a silent declaration cannot override required audio or detected playback.
Review freshness compares the kind-specific inputs in `vn_checks.REVIEW_INPUTS`, or the whole tracked inventory for other kinds. Follow the shared contract; do not require identical snapshot IDs for unaffected source reviews. Explicitly invalidate additional semantic dependencies.

Frames must come from the reviewed build. Mockups are not screenshots; anticipated output is not a log.
Retain relevant original outputs and enough actual scene observations to support the claim. A transcript can support a text check; code can support an implementation check; neither establishes perceived pacing, image quality, or sound. Label prior reports that have not been independently repeated. Report an absent artifact as unavailable evidence, not proof that the action never occurred.
Without listening capability, audio existence, decoding, and signal levels may be checked while listening remains unverified. The same rule applies to unavailable visual perception. Use an explicit review-candidate handoff when needed; unperformed required perception cannot qualify as verified completion or be concealed by a different review method.
Preserve disagreements between model review, agents, and deterministic tools; majority voting does not resolve contradictory evidence.

## 2. Work and scene examination

Extract the concrete claim to test, such as "this argument still conceals the character's real motive."
Observe what a player can know, misunderstand, and feel, then compare the actual presentation with the direction.
Support judgments with local evidence and necessary context; retain defensible alternative interpretations.

Revisit the documented craft benchmarks on the integrated slice and again on the whole-work candidate, including ordinary and demanding scenes. Retrieve the criteria from the existing direction records and follow their reference-evidence limits in [research foundations](../../vn-direct-project/references/research-foundations.md). Record the concrete shortfall or observed basis for meeting each applicable criterion, with candidate scene/task locations and actual evidence. Route material gaps through the existing revision and recheck process. A justified different treatment may serve this source better than imitation; explain it from the work and observed result. Keep unavailable observations unverified, and do not relax a criterion merely to accept the current implementation.

| Area | Problems to seek |
|---|---|
| Adaptation coverage | Missing destinations, abrupt ending, unacknowledged substitution of summary for scenes |
| Editorial source | Extraction errors, questionable edition wording, inconsistent terms, and unsupported corrections; verify a documented disposition for each material anomaly |
| Language/character | Converging voices, over-explanation, generic phrasing, unchanged expression despite changed relationships |
| Narration | Lost narrative attitude, viewpoint breaches, ambiguity prematurely resolved by images |
| Attribution | Anonymous short replies, a listener's portrait mistaken for the speaker, quotation layers or permitted names lost in history/resume |
| Causality/time | Missing premises, prematurely known facts, contradictory time, costume, or season |
| Emotion/pacing | Weak ordinary scenes, repetitive music fatigue, purposeless enforced waits, constant climaxes |
| Performance | Expressions contradicting subtext, identity drift, missing prop/hand states, a pre-action pose held after the narrated action is complete |
| Visual organization | Text and imagery competing, UI hiding the current focal object or gesture at supported text sizes, incompatible characters and backgrounds |
| Sound organization | Missing dramatic development or action articulation, ambience substituted for every sound function, music explaining emotion too early, loops disrupting pauses, voice performance contradicting relationship stage |

Trace critical setup/payoff chains rather than merely finding repeated words.
Follow the scene production pass into actual assets and `.rpy` cues: verify introduction, use, event boundary and aftermath for pivotal objects/actions. In native mode, an empty scene-index beat list is not an implementation defect by itself. Inspect the native authority. Compare repeated ordinary exchanges as well as unique CGs; a consistent palette cannot establish sufficient performance.
Give normal and exceptional scene types an opportunity to be observed; record sampling honestly instead of calling a sample an exhaustive audit.
Before complete delivery, perform whole-work coverage and main-story continuity review beyond the early slice.

For each consequential audiovisual event, record its beat or line, preceding context, the intended disclosure boundary, observed onset/offset, and how the effect changes on fast, slow, automatic, paused, or resumed reading. Include screenshots, playback locations, or execution evidence appropriate to the claim. A scene-wide screenshot cannot prove that a clue appeared at the correct sentence, and a full-route traversal cannot prove the timing of a silence.

Listening observations identify the actual track or generated output, in-game context, passage listened to, and heard result: loops, transitions, intelligibility, repetition, and dramatic fit. Measurements may substantiate clipping or level claims but cannot describe an experience the reviewer did not hear. Intentional silence needs a creative basis and inspection of when it occurs; it cannot excuse missing required sound.

Refine observed defects and test specific artistic hypotheses until the intended effects have adequate evidence. Do not impose production-hour, revision-count, image, expression, branching, or voice quotas. A short linear work may need restrained means; it still requires examination of the actual choices and continuous experience.

## 3. Interaction, runtime, and accessibility

Construct reachable entry states. Jumping directly to a label helps locate a problem but does not alone prove reachability from the beginning.
Reach critical endings through actual paths and inspect conditions for unreachable or uncovered branches.
Use justified equivalence classes and risk-based combinations. A single main route cannot cover all state histories.

| Situation | Key observation |
|---|---|
| Before/after a choice | Option wording matches action, feedback is perceivable, and correct state changes |
| Reconvergence | No duplicated item acquisition, references to absent events, or inconsistent knowledge |
| Save and restart | Text position, route state, images, sound, and control restore coherently |
| Rollback/reselection | State and presentation follow policy; external side effects do not repeat |
| Read-text skipping | Unread branches and decisions are not accidentally bypassed |
| Window/device interruption | Pause, resume, focus, and audio remain usable |
| Fonts/frame | Long necessary text, special characters, chosen sizes, and target layouts remain readable |
| Work-specific task | A comparison, map, codex, or other central feature remains practical at the target size; collapsing a layout must preserve the purpose of the task |
| Input/menu | Claimed devices can complete navigation; essential controls do not require hover or precision clicking |
| Alternative information | Essential sound/visual events remain available without premature disclosure |
| Distribution | Correct entry point, complete dependencies, reliable exit and restart |

Accessibility preserves the creative intention while providing dependable access to essential content.
Names, descriptions, codices, and history must respect player knowledge; assistance must not reveal a concealed identity.
Distinguish deliberate emotional discomfort from a feature that cannot be used.
Record the operating system, Ren'Py build or exported browser runtime, input method, viewport, and actual device or emulation. A narrow desktop viewport is evidence for that layout only. Test orientation or enlargement where supported and recheck the central tasks, not just horizontal overflow.

## 4. Defects and gate conclusions

Use shared defect severities `blocker/major/minor` and statuses `open/fixed/verified/accepted`.
A blocker or major issue requires actual verification before release; `accepted` cannot conceal an unresolved major defect.
For each finding, record location, entry conditions, observation, expected basis, impact, evidence, owner, and recheck method.
Source issues point to units, runtime issues to paths/logs, and performance issues to specific frames or sound moments.

The following usually block the corresponding completion claim:

- Broken main flow, unreachable intended ending, or unhandled full-work content.
- Missing required assets, remaining placeholders, or mismatched voice and text.
- Unsupported distortion of character/causality or premature essential disclosure.
- Unreadable text, blocked input, or damaged saves.
- Missing delivery or evidence for promised platforms and features.
- Evidence belonging to an older snapshot rather than the present candidate.
- Required audiovisual perception or core-task usability still unverified.
- A final package using another engine or a handmade browser reader instead of Ren'Py.

Offer comparisons for debatable aesthetics rather than automatically assigning severe defects.
A deliberate silent, linear or static treatment can meet the goal. Its earlier approval does not settle a new finding about comprehension, continuity or dramatic effectiveness. Treat an artistic rationale as a hypothesis; compare a concrete alternative when a material weakness remains. Do not close a missing production task solely by renaming its absence a style choice.
Return a real blocker to its earliest faulty dependency and continue independent work. Do not change the rule merely to pass the same result.

## 5. Human feedback and revision

Only observations or feedback from real people count as `human_playtest`. Record actual recruitment and sample limits; do not infer universal reception.
When authorized to arrange testing, have target readers encounter the real candidate with neutral tasks and questions.
Observe comprehension, choices, and interruptions before asking why. Avoid coaching answers by first explaining the intended effect.
Retain counterexamples and disagreement; distinguish preference, usability, comprehension, and audience mismatch.
Treat a real reader's report of losing the speaker or missing a decisive action as evidence to investigate at the relevant beats. Reproduce the conditions, examine the attribution/event cues and test a repair. The director's explanation of intended restraint does not erase that observation, and one reader's preference does not establish a universal art or music quota.

When human feedback is unavailable, finish the internally verified candidate and identify the unverified human experience. Continue all available agent and tool reviews; missing human feedback does not waive required internal visual, listening, or usability evidence.
If `public_release` is true, the shared public-release gate requires full human-playtest evidence. Continue authorized internal work without falsely satisfying that requirement.
Do not fill the human field with agents simulating player personas or demand repeated approval for already authorized fixes and packaging.

For every revision, state the problem, change hypothesis, observation method, and affected dependencies.
Compare actual versions afterward. If the change fails to improve the work, retain the stronger version and reconsider the cause.
The final review should let the director distinguish supported judgments, plausible interpretations, and issues needing another kind of evidence.
