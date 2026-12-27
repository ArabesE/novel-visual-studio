# Production decisions and recovery

## Capability probe

Record the actual environment in `direction/production-plan.md`: file access and persistence, text/OCR extraction, Python, installed engine/version, target packaging, visual generation, reference-image editing, audio generation or acquisition, listening, image inspection, runtime inspection, and real-user feedback. Test a harmless operation where capability is uncertain. Discover relevant available connectors rather than guessing names or endpoints.

Separate available, tested, untested, and unavailable. Skill instructions cannot add a missing service, grant rights, provide credentials, or guarantee a model's consistency. Do not send a whole unpublished novel to an unrelated service merely because it is available. Use task-relevant authorized tools and the minimum necessary material.

For media, verify the tool's output format and editing support before promising layers, transparent sprites, multiview character consistency, voice continuity, or music stems. Track the files actually returned. Check for Sound in the host's available and deferred tools before choosing how to generate music or effects. Check both director and worker access. Never use a render as a connection test. Follow the [audio sourcing guidance](../../vn-produce-audio/references/audio-production.md#choose-a-source-for-each-cue) for alternatives. Document deliberate silence as a creative choice and test it.

Choose a toolchain by the operations the work needs: reference-guided image creation/editing; reusable layers or aligned variants; audio composition/acquisition, editing and mixing; Ren'Py staging; and direct inspection. Test one complete revision cycle on representative material before scaling. Record the actual tool, input/master, editable output, export, engine integration, and inspection method in this existing plan. A tool name in a research article is evidence of that creator's workflow, not a dependency automatically installed or authorized here.

For audible work, establish who or what can actually receive and evaluate sound during the slice. Verify uncertain perception with known audible and silent samples; a tool claiming playback without delivered audio is insufficient. If listening is unavailable, finish independent cue planning, asset acquisition/production and engineering, prepare precise audition passages, and keep the perceptual decision open. Discovering this only at final packaging wastes the opportunity to revise the sound language.

Ren'Py is mandatory for the playable project and delivery. Verify the real SDK, its provenance and version, installed commands with `--help`, and official documentation. Preserve editable `.rpy` sources and an actual Ren'Py build. A browser target must use Ren'Py's web exporter; a handwritten HTML/JavaScript reader or another engine does not satisfy this contract. The included UI is an engineering scaffold with reading controls; its layout, typography, localization, motion behavior and integration require work-specific design and actual inspection.

Probe Ren'Py before promising a final format. If it is missing, resolve installation and platform dependencies through available authorized channels. Continue source analysis, assets, and native Ren'Py implementation while a concrete blocker remains. Preserve useful materials from an existing non-Ren'Py version and migrate its runtime deliberately. Do not infer from a cloud environment or convenient browser preview that the requested engine can be replaced.

Keep fidelity and quality separate. Exact text hashes answer whether a transformation changed characters. Independently read the extracted text for source-edition errors, extraction damage, and meaningful irregularity; resolve findings through the shared editorial record. Preserve immutable source and justify any change in the authored text. Material-life research supports interpretation but cannot replace studying voice, character self-presentation, narrative distance, and the effects of competing treatments.

## Scale and resource allocation

Estimate the work from a scene inventory after whole-source reading. Distinguish unique locations, temporal states, characters, costumes, poses, facial/performance combinations, significant CGs, recurring motifs, one-off audio, voice lines, transitions, interaction complexity and target devices. Reuse should follow real continuity, not eliminate narrative differences.

Track estimated and actual effort/cost separately. Investigate the expensive/high-risk scenes early. Allocate adequate editing, integration and polish after asset production. Do not treat the number of generated images as progress toward artistic coherence.

No universal percentage allocation, minimum session duration, or per-chapter resource quota is imposed. Use explicit task priorities: meaning/continuity and reading failures first, representative performance and recurring presentation next, then confirmed detail improvements. A fixed portrait, linear story, or sparse sound can be justified by the work; verify the sustained experience before accepting the restraint. Do not expand scope merely because more features can be produced.

## Choosing interaction

Identify who the player is, what they can know, what an action expresses, and whether altered agency changes the source's meaning. A linear reading experience can fully meet the objective. If choices are useful, distinguish changes in plot, interpretation, relationship performance, discovery order and self-expression. Make promises to players legible and honor them.

Avoid accidental game requirements: relationship meters, branching routes, multiple endings, puzzles, collectibles, fail states and timed choices need work-specific justification. A narrow compiler is not a reason to standardize the whole artistic form.

## Recovery protocol

1. Confirm the source/version and project root. Read the last completed task, unresolved defects and operation receipts.
2. Verify output existence, approved hashes and references. Do not infer completion from task prose alone.
3. For an uncertain external operation, check its receipt or resulting media before any retry. Never erase the uncertainty by marking it failed.
4. Reopen tasks whose dependencies changed. Preserve unaffected assets and records.
5. Assign distinct output paths and a single merger for shared registries. Avoid parallel read-modify-write on the same JSON.
6. Write a concrete continuation note before a context/session boundary, including what is done, where evidence lives, what is uncertain and the next executable steps.

The scripts use atomic individual file writes, not a multi-file transaction database. A process can still stop between updates. Inspect partial imports or compiler receipts rather than treating retries as universally safe. Do not promise a background job without an actual supported runner.

## Rights and publication

Record the input's actual authorization and source, and the origin/license basis of media, fonts, performances and translations. Do not invent clearance. Ask about a material unknown when it prevents the requested use; avoid turning routine private preparation into an unrelated legal workflow.

Keep the requested delivery separate from store publication. If Steam publication is later authorized, consult the current official content-survey and AI-disclosure requirements for player-facing generated content. Do not assume the discovery platform is the required runtime or distribution destination.

## Acceptance and stopping

Each refinement task states an observed defect or testable artistic hypothesis, proposed change, comparison and exit condition. Finish when the actual defect is resolved and the relevant gate is satisfied. Aesthetic uncertainty may justify targeted experiments; it does not justify endless unexamined regeneration.

Deliver actual files with verified entry points and truthful evidence classes. A first complete implementation is a candidate that still needs the substantive reviews. If a required production or perception capability is missing, finish independent work and identify the exact remaining artifact/capability; label the handoff as awaiting review and do not freeze a verified delivery. Numeric audio measurements cannot replace listening, and automated fast-forward cannot replace continuous reading and scene review. Missing human playtesting alone remains compatible with the internal-candidate allowance. Record actual observed defects and supported improvements; do not add ceremonial revisions or backfill paperwork to imitate work that was never performed.
