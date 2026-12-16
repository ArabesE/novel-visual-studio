# Quality Gates

## Contents

1. Stage prerequisites
2. Substantive assessment
3. Evidence freshness and execution
4. Revision and release boundaries

Gates define prerequisites for the next stage. Continue when they are met. Ask only about unresolved decisions that materially change the work, costs, authorization, or publication scope. Rework locally and preserve valid approved work. When assumptions change, invalidate affected dependencies and reopen the relevant gate.

## 1. Stage prerequisites

Use `vn_project.py gate --project <project-root> --stage <stage>` and inspect its actual result. Required artifacts and review kinds accumulate through prior stages. Keep this acceptance pipeline when extending a project; an alternative manifest or a handwritten success summary cannot replace it. Ren'Py is mandatory, including for browser exports.

| Gate | Required artifacts | Review and acceptance requirements |
|---|---|---|
| `analysis` | `direction/source-analysis.md`, `direction/characters.md`, complete source/reading records, `source/extraction-review.md` | Compare extraction with the original; document reading every unit; distinguish facts, interpretations, unknowns, and additions; current full `source` review |
| `direction` | Prior artifacts; `direction/creative-direction.md`, `direction/experience-design.md`, `direction/production-plan.md`, `direction/visual-direction.md`, `direction/character-performance.md`, `direction/interface-design.md`, `direction/style-validation.md` | Trace source evidence to experience, design, and tests; conduct work-specific research; compare substantive candidates; probe real tools and estimate effort; current full `design` review |
| `script` | Prior artifacts; complete scenes, state, information layers, reviewed source coverage, and `source/editorial-review.json` | Preserve the source's ending, setup/payoff, language, and ambiguity; current full `literary` review; no unresolved textual anomalies, unmapped units, dangling scenes, or structural errors |
| `slice` | Prior artifacts; `direction/slice-plan.md`, an integrated Ren'Py slice with `.rpy` sources, and qualified engine execution evidence | Represent ordinary reading and highest-risk expression; current `visual/audio/accessibility/runtime` reviews with `slice` or `full` scope; run the real game and test the defining interaction |
| `production` | Prior artifacts; whole-work integration, approved assets, and task records | No planned media presented as finished, unreachable intended endings, or wrong information disclosure; current full `playthrough` review; preceding review kinds now require full scope; registered local polish may remain |
| `release` | Complete content, verified Ren'Py `engine_version`, explicit `targets`, `release/README.md`, and `direction/save-compatibility.md` | Release structural checks; current full `source/literary/design/visual/audio/accessibility/runtime/playthrough/release` reviews; no unverified major defects or missing/stale/unapproved required assets; qualified Ren'Py build and playtest records; all review evidence current for its relevant inputs |

Check the [specialist handoffs](project-contract.md#specialist-handoffs) in `status`. Each gate requires a completed, evidenced contribution from each role due so far. Analysis needs source analysis and review. Direction adds experience, visual, character, interface and sound design. Script adds adaptation. Slice adds art, staging and engineering. Release adds delivery. Follow up on later tasks and open defects even after an initial handoff. The task log reports declared execution, without independent access to the host's worker history.

At direction, inspect actual alternatives across character presentation, reading and secondary screens. At script, check each [portrayal decision](project-contract.md#character-fields). At slice, inspect actual performance and interface flow, declare implemented UI sources, and attach captures to the visual review. Production and release additionally check approved master and sprite references for the applicable portrayals. Unseen people need no images. A CG-only approach for recurring figures still needs design references. A nominal role, an empty drawing, or an unchanged screen under another filename cannot satisfy the substantive review.

Every gate requires documented reading of the imported source. From `script` onward, every source unit requires reviewed adaptation coverage and editorial inspection, and the project must contain actual scenes. The editorial record must match the imported source hash and contain supported dispositions for suspicious text. A missing record from an older project requires a real editorial pass; do not fabricate a clean migration result.

The `slice` exception for limited review scope applies only to `visual/audio/accessibility/runtime` at that gate. It does not allow a slice review to satisfy whole-work production or release.

The release check additionally requires completed required tasks, `ui_status: "designed"`, and approved audio when `required_audio` is true. Every passing audio review requires an explicit `audio_mode: "sound" | "silent"` consistent with the actual work; an unset mode cannot silently waive listening. For CJK game languages, register an approved font through `font_asset` and verify real glyph coverage and layout. Set these fields after the corresponding work; changing metadata alone does not satisfy the substance.

When `public_release: true`, release also requires current full `human_playtest` evidence with a real human reviewer. An internal candidate may proceed without that evidence and must retain an honest unverified human-feedback status.

## 2. Substantive assessment

Automated tools check minimum artifacts, structure, and evidence metadata. Skills must perform the following substantive assessments; empty files or unsupported pass declarations do not satisfy them.

1. **Source and script.** Separately establish extraction fidelity, editorial soundness, and adaptation fidelity. Exact hashes can faithfully preserve damaged source text. Investigate apparent errors against the supplied original and reliable context, then document correction, annotation, or reasoned retention without overwriting the original. Do not normalize deliberate dialect, repetition, ambiguity, or roughness. Verify changed text in the authored scenes.
2. **Work-specific design.** Replacing the novel with a differently characterized work should invalidate important design reasons. Compare actual treatments of the same representative passage and preserve the observed reasons for the selected treatment. Material-life research, genre labels, palettes, and retrospective design prose cannot replace this comparison.
3. **Art and staging.** Inspect composed Ren'Py frames and continuous scenes for identity, space, gaze, attribution and information boundaries. Trace pivotal objects from setup through handling and payoff; verify the action boundary and resulting visible state. Compare the exact passage with visible details, including explicit absences; document supported subjectivity instead of accepting accidental contradiction. Test short exchanges and return from history/save for speaker recognition. Verify focal objects and gestures remain visible at supported text sizes. Check ordinary performance, pauses, reactions and image changes at their actual beats under relevant reading and restore conditions. A fixed portrait or held image needs observed support; a written rationale cannot excuse a confusing speaker or a pose that contradicts a completed action.
4. **Sound.** Assess the distinct functions of score, diegetic music, ambience, action effects and silence across the dramatic arc; examine consequential omissions and sustained ordinary reading. Actually listen to entries, exits, loops, mixing, slow/fast reading, skipping and resume. Procedural sound is valid production, but signal presence, RMS, peaks, decoding and silence measurements cannot establish musical development, credible effects or effective silence. Compare a concrete alternative when the current treatment leaves a material weakness. Use `audio_listening` for audible work; a genuinely silent design uses `silent_experience_inspection` and its creative basis. If perception is unavailable, record `unverified`; never invent hearing or remove intended audio to pass.
5. **Usability.** Exercise the defining reader task with realistic content on every claimed layout: locate related passages, compare testimony, inspect clues, choose, navigate, or resume as appropriate. Test the task beyond fitting controls on screen, especially small text windows, nested scrolling, and loss of comparison context on touch layouts. Include the work's justified reading/accessibility features. Distinguish viewport simulation, emulator testing, and physical-device results.
6. **Whole-work experience.** Include first launch, title, chapter boundaries, interruption/resume, final scene, credits, and menu return in continuous reading and presentation review. Examine setup/payoff, relationships, chronology, and media changes. Automated traversal is separate evidence. Record specific observations and actual repairs or supported decisions to retain the current treatment; do not manufacture iterations to satisfy a quota.
7. **Evidence integrity.** Record each review's actual methods and observations with its evidence. Agents may provide perceptual review only when the host exposes the relevant real media; tool-only measurements cannot impersonate that review. Mark unperformed work unverified. Do not invent scores, participants, devices, or exhaustive path coverage.

Native-engine authoring needs native syntax, control-flow, mapping, and real runtime checks. The initial data compiler only verifies its supported representation and cannot establish arbitrary custom-interaction correctness.

## 3. Evidence freshness and execution

Finish the actual review before calling `record-review`. Supply the existing findings file, genuine reviewer type, honest `scope` and `result`, repeated `--method` and `--observed` values, and real supporting evidence paths. A passing review must declare methods suitable for its kind; automated or waveform checks alone cannot satisfy editorial or perceptual reviews. The recorder creates the snapshot and `evidence_sha256`; it does not perform or certify the review.

Use the [project contract](project-contract.md) for exact fields and command options. Evidence files must remain present, nonempty, and unchanged from their recorded hashes.

Review freshness follows `vn_checks.REVIEW_INPUTS`: source, literary, design, visual, audio, and accessibility reviews compare their respective relevant inputs; other review kinds compare the full tracked inventory. A new illustration need not invalidate unchanged source-reading evidence. Explicitly invalidate any additional semantic dependency that the path filters cannot infer.

A review cannot be reused after its relevant inputs change merely because its record still says `pass`. Recheck affected content and register a new record. Preserve genuinely unaffected reviews.

From `slice` onward, retain qualified actual Ren'Py execution records using `record-run` with `--renpy-sdk` and `--engine-provenance`. Release requires build and playtest evidence. Inspect the SDK origin, executed launcher, captured version, original logs, scope, and observed behavior. An unrelated successful command, same-named mock, or metadata-only engine label cannot establish that Ren'Py was exercised.
The gate also requires the execution snapshot to match current tracked inputs, `inputs_unchanged: true`, and a log matching `log_sha256`. A command that changed accepted inputs needs follow-up verification of the resulting candidate.

Tool execution evidence and a content review serve different purposes. An exit code does not establish correct presentation; a screenshot does not establish reliable saves; an automated path traversal does not establish whole-work pacing.

## 4. Revision and release boundaries

Refine through a concrete problem, a change hypothesis, a comparison, and an exit condition. Repeated generation without an identified artistic problem is not evidence of effort or improvement. A first full implementation is a complete candidate; it reaches verified delivery only after the relevant substantive reviews, repairs, and current gates. Time spent, source completeness, image counts, and a polished cover cannot substitute for these outcomes.

First repair defects that break meaning, understanding, reading, saves, or continuity; then address substantiated detail issues. Do not impose fixed work length, event-illustration counts, branch counts, or per-chapter spending standards.

Use `qa/defects.json` consistently. A `blocker` or `major` defect must be actually retested and marked `verified`; `accepted` cannot suppress it at release. Record debatable aesthetic preferences separately from reproducible failures.

The release gate and `freeze` are separate steps. After passing the gate, provide actual Ren'Py distribution files under `release/` using repeated `freeze --package <project-relative-path>` arguments. Bare `.html`/`.htm` packages are rejected; an actual Ren'Py web-export archive remains valid. A renamed file, manifest, or source folder alone does not establish a playable release. Follow freezing with `verify-freeze` and deliver the editable Ren'Py project and evidence as well.

If tools, media, or target hardware are missing, complete independent authorized work and preserve the specific unverified items. Do not redefine a sample as the complete novel or disguise a missing capability with prompts and reports.

Human feedback may remain unverified for an internally verified candidate; required editorial, perceptual, and runtime checks still apply. If one of those checks cannot be performed, deliver a clearly labeled review candidate with concrete remaining work and do not freeze or claim completed production. Public-release readiness follows the explicit `public_release` requirement and still does not authorize uploading or publication by itself.
