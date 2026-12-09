# Delivery and Maintenance Protocol

## Contents

1. Completion claims and evidence
2. Freezing and building
3. Files, assets, and permissions
4. User handoff
5. Updates and publication
6. Official references

## 1. Completion claims and evidence

Use shared quality gates for stage status. Report content, internal review, runtime platforms, and audience verification separately.

| Claim | Required basis |
|---|---|
| Full playable candidate | Whole-source dispositions, actual scenes, ending, and an executed complete path |
| Complete adaptation reviewed | Literary and continuity examination, editorial anomaly dispositions, and whole-work coverage |
| Required audiovisual production finished | Approved assets, real integration, continuous-scene observations, visual review, and listening or inspected intentional silence |
| Internal engineering checks passed | Shared checks, original Ren'Py logs, and relevant executed tests |
| Platform verified | The actual distribution running on that platform with core-task observations and precise device/environment limits |
| Human playtest performed | Real participants, candidate version, observations or raw feedback |
| Ready for public publication | Target-platform and usage requirements satisfied, plus actual authorization |

An internally verified candidate may be delivered with human experience unverified. Required internal perception reviews remain separate: absent listening or visual inspection cannot be treated as a pass because files, hashes, waveforms, or a coherent palette exist. Supply an explicitly labeled review candidate while finishing independent work; do not freeze it as verified delivery.
For `public_release: true`, the shared contract also requires full human-playtest evidence. Do not bypass that gate or stop unrelated authorized internal work.
An incomplete stage can still yield a useful project snapshot, clearly labeled with its nature and resumption path.
Before complete delivery, close serious defects involving main flow, required media, saves, readability, and essential source content.

## 2. Freezing and building

Use shared snapshot and manifest commands and their actual schema. Do not replace failed outputs with a manually written "all passed" record.
Use the contract's SDK-bound engine receipts for the required build and playtest evidence. Inspect recorded origin checks and actual invocations; traceable hashes or a passing structural gate do not certify SDK authenticity, audiovisual quality, or untested targets.

Follow this order:

1. Verify candidate Ren'Py source files, authoring mode, asset registry, and target platforms. For a web target, confirm an actual Ren'Py web export; handmade HTML readers and other engines cannot replace it.
2. Inspect pending tasks, stale evidence, placeholders, and serious defects.
3. Snapshot candidate inputs and record the engine, dependencies, and environment.
4. Build from those inputs and retain the actual distribution and checksums.
5. Test the distribution's launch, critical behavior, and save/resume; finish affected content and presentation checks.
6. Register completed reviews through `record-review`, run the release gate, and freeze through the shared tool with `--package` for each actual distribution under `release/`.
7. Run `verify-freeze`; if relevant content changes, create a new candidate and recheck affected work.

Generation assets must already exist and be approved. Rebuilding does not require generating the same image or recording the same line again.
Keep service receipts, accepted outputs, and checksums to prevent duplicate paid work after interruptions.
If an external operation's outcome is uncertain, inspect its receipt, service result, or local output before retrying.

The build record should reproduce accepted game content, without claiming that a generation model will recreate identical media bytes.
Exercise the supplied rebuild entry point from the supplied Ren'Py project and existing assets. Record the engine version and command; investigate changed content or missing inputs. Do not promise byte-identical archives when build metadata varies, or accept a reproducible package as proof of artistic quality.
Do not add untested platforms to the success list. Distinguish missing export tools from missing runtime validation.
Check that the distribution does not depend on original development paths; use a clean or isolated location to expose hidden dependencies.

## 3. Files, assets, and permissions

Choose included files according to purpose, recipient, and actual licenses. A private project handoff and public game package may contain different material.

| File group | Requirements |
|---|---|
| Playable package | Correct platform entry point, required runtime assets, version, and launch instructions |
| Authoritative project | Actual Ren'Py script/scene source, custom modules, pinned dependencies, and exercised build entry point |
| Source traceability | Source edition and scene mapping; original text redistribution only within permission |
| Formal assets | Images, audio, and fonts actually used, with registry records |
| Editable material | Layers, masters, recordings, stems, or project files that genuinely exist and can be supplied |
| Verification | Manifest/snapshot identity, relevant original logs and test commands, actual frames/media references, scene observations, dispositions and rechecks, and coverage limits |
| Provenance/credits | Creator, source, authorized use, redistribution limits, and required attribution |

Record editing limits:

- Layered files permit layer editing; a flat image is only editable as a flat image.
- Raw recordings, per-line voice files, music stems, and final mixes are distinct deliverables.
- Prompts and parameters can be production records but cannot replace formal media or original editing projects.
- Permission to use an asset in a game does not automatically permit reselling or redistributing the raw asset.

An approved final mix may fulfill a project's audio requirement without stems; document its maintenance limit.
If the project explicitly promised layered files or stems, keep that deliverable incomplete until real files are obtained.
Check the relevant license scope. State actual uncertainty when specialist judgment is needed rather than inventing a definite legal conclusion.

Remove keys, tokens, temporary signed URLs, personal account configuration, and unrelated private data.
Runtime generation or networking must be an explicit feature with appropriate credential and failure handling. Never require players to use a developer's secret key.

## 4. User handoff

Lead with what the player can use, then provide the production-maintenance entry point. Keep development setup out of ordinary first-play instructions.

Include:

1. Game title, version, adaptation scope, and playable content.
2. Which file to open, supported platforms/input, and how to save and exit.
3. Important creative choices and their relationship to the source.
4. Completed checks, platform execution, and actual human-feedback status.
5. Project/editable-asset locations, rebuild entry point, save compatibility, and update method.
6. Known issues, specific unverified items, and applicable attribution.

The player need not understand internal task queues or asset IDs before playing.
If file creation, persistence, or transfer fails, identify the unavailable file accurately. A written path does not establish successful delivery.
Retain project state after handoff so later changes start from the known delivered version.

## 5. Updates and publication

Begin updates from the delivered version and a reproduced problem. Do not regenerate the whole project on an unknown baseline.
Trace changed content to audio, imagery, state, mappings, saves, and tests. Invalidate and recheck through shared mechanisms.
Keep prior packages, migrations, and recovery options. Explain player-visible effects in public update notes.

Publish only to authorized destinations and within the authorized scope.
Before Steam or another store submission, reread official rules for platforms, languages, features, actual gameplay imagery, content surveys, and generated-content disclosure.
Base store claims on the final distribution. Do not present planned future features as available support.
A local game, publication materials, or Steam research does not itself authorize going live.

## 6. Official references

- [Ren'Py distribution builds](https://www.renpy.org/doc/html/build.html)
- [Ren'Py saves and rollback](https://www.renpy.org/doc/html/save_load_rollback.html)
- [Steam review process](https://partner.steamgames.com/doc/store/review_process)
- [Steam content survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)

Consult these for the target version and current requirements. Platform review does not replace the plugin's completeness and creative-quality assessment.
