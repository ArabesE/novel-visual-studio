---
name: vn-review-game
description: Independently review a visual novel's source coverage, characterization, information continuity, actual audiovisual presentation, runtime behavior, and delivery evidence. Use for quality gates, vertical slices, whole-work editing, regression checks, release candidates, and real player feedback. Keep tool checks, agent review, and human playtesting distinct and never invent unperformed verification.
---

# Review the Work and Playable Build

Find reproducible problems using the source, approved experience goals, and actual game. Separate observations, interpretations, preferences, and missing evidence; drive specific revisions.

## Load the review basis

1. Read the [project contract](../vn-direct-project/references/project-contract.md) and [quality gates](../vn-direct-project/references/quality-gates.md).
2. Read `project.json`, the current snapshot, review task, existing defects, and changed scope.
3. Read the relevant source units, character material, authoritative scenes, and real assets; verify that they belong to this candidate.
4. Read the [review and evidence protocol](references/review-protocol.md), then select checks for the current risks.

Whole-work review covers the whole work. Do not extrapolate a slice verdict to later chapters. Label a local regression check with its actual coverage.
For an explicitly bounded evidence packet without the writable project, deliver a scoped findings report for its owner to register. Do not fabricate a snapshot, claim a gate result, or treat missing packet contents as missing project files.
Verify that the actual candidate uses Ren'Py, including its real web export where applicable. A different engine or handmade HTML reader is a migration candidate, not an acceptable final engine. Preserve useful existing text, media, and reviews while directing the build owner to migrate them.

## Set an independent, bounded review task

State a bounded question and provide the relevant source and actual artifacts without supplying a desired verdict or treating the producer's self-assessment as fact. For example, check whether a misunderstanding is supported, later chapters lose quality, a choice updates state correctly, or an update breaks old saves.
First observe the scene and necessary source evidence, recording received information and reading effects; then compare with the creative goal.
Allow access to the whole work and preceding context where characterization requires it. Independence must not remove essential context.
For version comparisons, hide labels such as "new," "old," and "recommended" where feasible; record presentation order and scope.

Use actual reviewers and execution records. Multiple agent reactions remain agent review, not a population of human testers.
If human playtesting has not occurred, complete all available checks and record the unverified external experience. Do not make waiting for humans the default stopping condition.
When `public_release` is true, retain the shared contract's full human-playtest requirement for the public release gate; continue authorized internal work meanwhile.

## Keep four forms of evidence separate

| Evidence class | Required support |
|---|---|
| Structure and text checks | Input version, rule, source/scene positions, and actual output |
| Real engine and interaction | Environment, engine version, operation or command, logs, and path coverage |
| Audiovisual and reading review | Actual frames/audio, scene context, observations, and reasons |
| Human experience | Real participants and method, observations or raw feedback, and sample limits |

Use the shared review method fields and installed command help to distinguish source reading, frame inspection, continuous-scene observation, listening, static analysis, and actual runtime exercise. Name the inputs actually perceived and the relevant limitations; reading code, a transcript, or an earlier report cannot establish audiovisual observation. Preserve useful original evidence instead of relying on a self-authored pass summary. A tool-only check cannot supply a perceptual or editorial pass.

Complete the review and write its findings first, then call shared `record-review` with the actual kind, reviewer, scope, result, findings file, and supporting evidence paths. Use repeatable `--method` and `--observed` options for the methods actually used and concrete observations made; follow the shared contract's accepted values and requirements for each review kind.
The command creates `qa/reviews/<id>.json`, including `snapshot_id` and `evidence_sha256`; it records supplied conclusions without performing the review.
Use `pass/fail/unverified`; explain genuine exclusions in findings instead of inventing a conflicting status.
Use `slice` or `full` honestly. Changed evidence or relevant reviewed inputs disqualify acceptance; an unrelated snapshot-ID change alone need not do so. Follow `REVIEW_INPUTS` and explicit dependency invalidation.
For intentional silence, still create the required audio review: explain the work-specific decision and inspect the silent experience.

## Verify the entire adaptation

Check links between `source/units.jsonl`, `source/coverage.json`, and the actual authoritative script.
Verify real destinations for retention, adaptation, transfer, merging, relocation, and omission; ensure additions are recorded.
Return to the source for important characters, chronology, causality, viewpoints, setup/payoff, and the ending.
A syntactically complete coverage record still needs semantic scrutiny: "adapted" cannot conceal a lost relationship or narrative voice.
Inspect suspicious edition wording, inconsistent names or objects, apparent extraction errors, and contradictory stage directions. Record each anomaly's source location, corroborating evidence, and disposition: preserve intentional ambiguity, retain and explain an uncertain reading, or make a justified tracked correction. Exact text matching is useful but cannot resolve an editorial defect. Never silently normalize an unusual voice or invent a correction.
Use the shared `source/editorial-review.json` contract to bind reviewed units and anomaly decisions to the actual imported source hash and implemented changes.
Inspect ordinary passages, transitions, and the ending, not only impressive scenes or easy examples.

Check that expression across relationships, pressure, and life stages remains coherent; preserve supported contradictions and growth.
Separate world facts, character beliefs, player knowledge, and information currently allowed on screen.
Inspect nameplates, portraits, audio, history, save thumbnails, codices, achievements, and alternative descriptions for premature disclosure.
For unreliable narration, check whether images accidentally convert ambiguity into objective fact.

## Examine the work-specific experience

Judge actual effects of visuals, interaction, sound, and reading rhythm against the creative direction and its documented craft benchmarks; asset counts do not establish quality.
The first complete readthrough identifies a full candidate for review. Consistent styling, complete text, or a working ending cannot replace examination of the work's dramatic choices and their effects in continuous scenes.
Inspect ordinary dialogue and difficult passages. Locate concrete mismatches between lines, expressions, camera, music, and player actions.
Trace the [scene production pass](../vn-stage-scenes/references/staging.md) into actual native or structured implementation. Check speaker/quotation attribution, significant objects and their setup/payoff, decisive actions and resulting states, and whether the focal image survives enlarged text. When sparsity weakens an actual scene, inspect an adequately produced alternative; direction prose alone cannot close the finding.
At decisive beats, locate the exact first permitted reveal, onset and end of a sound or silence, and point of transition. Observe before, during, and after that boundary; include alternative reading speeds, interruption, and return. Record the text/beat ID and observation so a one-page-early cue cannot pass a broad scene-level check.
Check identity, performance, spatial, and whole-frame consistency in the actual game dimensions.

- Reconstruct the cast from the source before reading design rationales. Compare the roster, permitted first views and independent design studies to ordinary passages, event illustrations, and the return to reading. Check whether reuse, a single shot, or omission serves each passage. Reject missing acting or unintended ambiguity with the specific beat and its effect. Preserve meaningful concealment. An absent sprite alone is no defect.
- Review title, ordinary text, populated history, save/load, settings, confirmations and return as a connected sequence. Identify which layout, type, navigation or feedback choices express this work beyond a background and tint. Check secondary screens for unadapted fallbacks. Try finding a passage and resuming with enlarged text. Attach real frames or a recording beneath `qa/` using `--evidence` for the visual gate. Record what changed under interaction and where the visual system succeeds or fails.
- Compare actual handoffs to task claims. Distinguish work performed locally, independently delegated results and unavailable checks. Do not infer review independence from role names.
Listen to loops, transitions, voice acting, and important sounds; filenames, waveforms, and descriptions cannot establish emotional performance.
If the reviewer cannot actually view or listen to a required aspect, mark that judgment unverified and state the missing capability. Engineering measurements remain valid within their narrower scope; they cannot satisfy the missing perceptual review. A build with such requirements unresolved remains a review candidate while independent work continues.
Test fast, slow, automatic, paused, and resumed reading instead of one successful default-speed playthrough.

Check that options communicate the intended action and provide the promised feedback and consequences.
Allow linear structure, silence, sparse motion, dense prose, extravagant staging, and deliberate discomfort when grounded in the work.
Do not turn personal taste into universal requirements or automatically add affinity scores, multiple endings, or minigames.
Describe aesthetic concerns as observation, possible cause, effect, and a comparable revision; do not approve through an averaged score.

## Verify runtime and product behavior

Locate `../vn-direct-project/scripts/vn_project.py`, inspect its installed help, and run shared checks with `--project`.
Read actual outputs, including the contract's SDK-bound Ren'Py execution receipts, then verify runtime and experience claims those checks cannot prove. A recorded engine name or successful arbitrary command cannot stand in for real engine execution.
Exercise main flow, critical branches, reconvergence, endings, significant state combinations, and repeated entry.
Record main-route traversal, targeted path tests, and continuous reading review separately. Fast automated traversal does not establish pacing or performance quality.
Check save, load, rollback, restart, persistent unlocks, read-text skipping, and the declared public-save compatibility policy.
Check all promised input methods, frames, languages, fonts, audio controls, and accessible paths.
For each claimed target, complete the central tasks with its actual input and space constraints: read, advance, compare or inspect when applicable, save, leave, resume, and return from custom screens. Check practical usability as well as clipping. Record real devices, emulation, and viewport-only checks distinctly.
Verify launch, resources, exit, and resume from the real distribution, not only the development directory.

For large branching spaces, report covered conditions, edges, endings, and untested high-risk combinations.
For native scripts, use real engine execution and targeted checks; simple regex scans or JSON validity do not establish native control-flow correctness.
If an engine, display, audio path, or device is unavailable, record the missing evidence and continue other checks. Never manufacture substitute pass logs.

## Classify, route, and recheck findings

Use `qa/defects.json` and the shared severity/status values. Include reproduction conditions, expected behavior, observation, evidence, impact, and owner.
Separate release blockers, current-stage blockers, nonblocking improvements, and debatable artistic choices.
Incomplete flow, missing required media, damaged saves, unreadable essential text, and unsupported character distortion cannot be offset by good art.
An approved unvoiced design is different from missing promised voice acting; evaluate the actual commitment.

After revision, recheck the original problem and affected dependencies. Preserve unaffected valid evidence rather than repeating every check.
If repeated attempts do not improve the result, compare concrete versions and report the design or capability issue; retain the stronger version.
Route supported aesthetic disagreements to the director instead of flattening the work's personality to remove disagreement.

Deliver review records, defects, and an evidence index under `qa/`, using the shared schema.
State which next step is supported, what remains blocked, and which external experience is unverified.
Continue the planned workflow when internal gates pass; do not add per-stage user approvals.
