# Novel Visual Studio

Use the **VN Project Director** skill (`vn-direct-project`) as the main entry point. Supply the complete source novel and, when known, the desired game language, target devices, budget or material constraints. The director can infer ordinary reversible choices and continues through internal production gates without requesting approval at every step.

Example request:

> Use Novel Visual Studio to turn this complete novel into a finished visual novel. Analyze the work before choosing its art, interaction, sound and staging. Preserve the complete agreed scope. Save a recoverable project and verify the actual game before delivery.

All plugin instructions, code and metadata are English. The game's text and the conversation follow the user's language requirements. The compiler does not automatically translate prose or scaffold controls; implement and verify project-specific localization during production.

## Included responsibilities

One director coordinates full-source analysis, adaptation, experience design, visual development, art production, audio production, scene staging, game engineering, independent review and delivery. The workflow derives artistic decisions from the particular source; the package contains no genre style presets or fixed quotas of choices, illustrations or voice lines.

Production includes a scene-by-scene handoff for speaker attribution, consequential objects/actions, reusable character performance, event CG variants, and distinct sound functions. The art and audio skills describe editable production routes and early in-engine rehearsals, supported by documented creator workflows. Reviews trace those decisions into actual frames and cues; a claim of intentional restraint does not dismiss an observed comprehension or continuity failure. All of this uses the existing project records and acceptance pipeline.

The local Python tools require Python 3.10 or later. Their source importer handles TXT, Markdown, DOCX and EPUB with the standard library. Text PDF import also needs `pypdf`; image-only pages require a separate verified OCR workflow. Every extraction requires comparison with the original, particularly notes, typography, images, tables and reading order.

Ren'Py is mandatory for the playable project, representative slice, and final game. The package includes a small Ren'Py compiler and a neutral reading-control scaffold for engineering prototypes. Complex staging, NVL, cameras or custom interaction should be implemented specifically for the work or moved to explicitly owned native Ren'Py files. Browser delivery must be a genuine Ren'Py web export; handwritten HTML/JavaScript readers and other engines cannot substitute. The scaffold must be adapted and reviewed as part of the work's design.

## Actual environment requirements

The host needs filesystem and command execution for project tools, suitable image generation/editing and inspection for art, actual audio tools or usable supplied/licensed audio for sound, and the target engine for runtime/build verification. The plugin probes real availability rather than inventing capabilities. It does not include paid media credentials, an MCP server, a music-generation service, voice models, or the Ren'Py SDK.

Source, coverage, scene data, assets, task receipts, dependencies and review evidence stay in the game project. Do not write them into the plugin. Continue an existing project by supplying its directory; the director will inspect saved artifacts before resuming uncertain operations.

## Verification and limits

Structural checks detect several important production failures but cannot certify aesthetic excellence. Source fidelity, editorial quality, actual image/audio inspection, real engine behavior and human playtesting remain distinct evidence classes. The editorial record covers every source unit and documents supported treatment of suspicious text without overwriting the original. Review records declare actual methods and observations; waveform-only checks cannot satisfy listening, and automatic traversal cannot satisfy continuous-scene review. Core interactions must work as reader tasks on each claimed layout.

A first complete implementation remains a candidate until substantive review and supported refinement are complete. Qualified engine receipts bind real commands to the actual Ren'Py SDK/version and provenance. Release freezing requires current build and playtest evidence and rejects bare HTML packages. A bounded state check does not establish exhaustive path coverage. An internally reviewed candidate may lack human playtesting, but required editorial and perceptual reviews still apply. If perception or runtime access is missing, preserve an explicitly unverified review candidate and continue independent work. Public release requires the stronger release gate and separate publication authorization. There are no minimum time, image, expression, voice, branch, or revision quotas.

Run the portable tool checks from this plugin directory with:

```sh
python -m unittest discover -s tests -v
```

Use the installed engine's current help and official documentation for actual Ren'Py checks. Read `skills/vn-direct-project/references/project-contract.md` for the canonical project contract and CLI entry points.

The optional `tests/engine_smoke.py` creates an original disposable fixture and runs an actual SDK. Pass `--engine <absolute-renpy-executable>`, an empty `--project <directory>`, and `--engine-provenance <existing-json>` recording `engine: "renpy"`, the actual SDK `source`, and the `verification` performed on its origin. The test copies that existing record and does not invent SDK provenance. On a verified Linux offscreen environment, add `--headless`; add `--build` to exercise Linux distribution building. The SDK and its platform dependencies are not bundled or downloaded by this test.
