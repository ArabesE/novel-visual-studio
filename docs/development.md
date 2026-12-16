# Developer guide

[Back to the project overview](../README.md)

This guide covers the production environment, repository structure, project tools, and verification workflow. For a new adaptation, start with the [project director](../skills/vn-direct-project/SKILL.md).

## Requirements

| Component | What it is used for |
| --- | --- |
| An agent environment with filesystem access and command execution | Reading the source, maintaining the project, and running local tools. |
| Python 3.10 or later | Source import, project checks, state tracking, compilation, and release records. |
| A real Ren'Py SDK | Running, testing, and building the game. |
| Image generation/editing and visual inspection tools | Producing and reviewing the work's art, alongside suitable supplied assets. |
| Audio tools or usable supplied/licensed audio, plus listening capability | Producing and reviewing music, ambience, effects, and any selected voice work. |

The director checks available capabilities before committing to a production route. The repository does not bundle the Ren'Py SDK, paid media credentials, voice models, or a music-generation service. Choose tools appropriate to the project and available environment; no particular commercial art or audio application is required.

### Source formats and languages

The standard-library importer handles TXT, Markdown, DOCX, and EPUB. Text PDF import additionally requires `pypdf`; scanned pages need a separate, verified OCR workflow. Compare extraction with the original, especially reading order, notes, typography, tables, and images.

Instructions, code, and metadata are English. The game and conversation follow the user's language requirements. Setting the project language does not translate prose or controls: implement and review the intended localization. For CJK text, supply an appropriate font and verify real glyph coverage and layout.

## Repository map

| Location | Purpose |
| --- | --- |
| `plugin.json` | Portable plugin metadata. |
| `.codex-plugin/plugin.json` | Codex plugin metadata. |
| `skills/` | Director, specialist instructions, references, and reusable tools. |
| `skills/vn-direct-project/scripts/` | Python project commands and checks. |
| `skills/vn-build-game/assets/reading_ui.rpy` | Neutral reading UI for engineering prototypes. |
| `tests/` | Portable tool tests, original fixtures, and optional engine integration checks. |

Keep each game in its own project directory. Novels, generated assets, progress, and review evidence belong there, outside the plugin source.

## Skill index

The director coordinates twelve specialists across production. Where permitted, the director dispatches independent work to subagents, gives each a distinct output and reuses available slots as the project advances. Run `status` to see assigned work and completed handoffs. See [specialist handoffs](../skills/vn-direct-project/references/project-contract.md#specialist-handoffs) for older projects and environments without delegation.

| Skill | Responsibility |
| --- | --- |
| [Direct the project](../skills/vn-direct-project/SKILL.md) | Scope, production decisions, coordination, recovery, and delivery. |
| [Analyze the work](../skills/vn-analyze-work/SKILL.md) | Full-source reading, voice, characters, structure, and evidence. |
| [Adapt the script](../skills/vn-adapt-script/SKILL.md) | Whole-work scene architecture and authoritative script. |
| [Design the experience](../skills/vn-design-experience/SKILL.md) | Player role, interaction, reading, accessibility, and interface. |
| [Develop the visuals](../skills/vn-develop-visuals/SKILL.md) | Work-specific visual language and compared creative treatments. |
| [Design the characters](../skills/vn-design-characters/SKILL.md) | Whole-book evidence, independent studies, choices about visibility, sprites and acting variants. |
| [Design the interface](../skills/vn-design-interface/SKILL.md) | Typography, screen composition, interface art, working styles and screen transitions. |
| [Produce the art](../skills/vn-produce-art/SKILL.md) | Actual art assets, editable production routes, variants, and consistency. |
| [Produce the audio](../skills/vn-produce-audio/SKILL.md) | Music, ambience, effects, voice decisions, and listening review. |
| [Stage the scenes](../skills/vn-stage-scenes/SKILL.md) | Character performance, space, consequential actions, pacing, and cues. |
| [Build the game](../skills/vn-build-game/SKILL.md) | Ren'Py implementation, state, saves, runtime tests, and packaging. |
| [Review the game](../skills/vn-review-game/SKILL.md) | Independent editorial, audiovisual, interaction, and runtime review. |
| [Deliver the game](../skills/vn-deliver-game/SKILL.md) | Verified packages, editable sources, provenance, and handoff. |

## Project tools

Run the CLI from the repository root:

```sh
python skills/vn-direct-project/scripts/vn_project.py --help
```

Every project command takes `--project <project-root>`. Read the relevant subcommand's help before use. The [project contract](../skills/vn-direct-project/references/project-contract.md) defines the canonical files, fields, source mappings, asset records, and review methods.

| Commands | Purpose |
| --- | --- |
| `init`, `import-source` | Create a project and preserve/import its source. |
| `status`, `check`, `gate` | Inspect progress, structure, and stage prerequisites. |
| `snapshot`, `invalidate` | Track content changes and their downstream effects. |
| `compile-renpy` | Compile supported scene data and registered media into Ren'Py. |
| `record-run`, `record-review` | Retain real execution results and reviews already performed. |
| `freeze`, `verify-freeze` | Bind and verify accepted content, evidence, and actual distribution files. |

For projects started before 0.4, inspect existing assets and tasks before continuing. The [character fields](../skills/vn-direct-project/references/project-contract.md#character-fields) distinguish unseen, incidental, illustrated and reusable portrayals. The slice checks the actual UI source paths and needs captured visual evidence. Use the [stage requirements](../skills/vn-direct-project/references/quality-gates.md) to locate missing work. Retain earlier art and reviews where still valid.

Production records cover speaker attribution, consequential objects and actions, character performance, event illustrations, and distinct sound functions. Art and audio guidance describes editable production routes and early rehearsals in the game. Reviews follow those choices into actual frames and cues. See the specialist references for the detailed workflows.

## Ren'Py authoring

Ren'Py is required for the playable slice, complete game, and distribution. A browser version must be a genuine Ren'Py web export from the same project.

The bundled compiler supports a small scene vocabulary and provides a neutral reading-control scaffold. Adapt and review that scaffold as part of the work's design. For complex staging, NVL layouts, cameras, or custom interaction, add project-specific modules or migrate explicitly to native `.rpy` authoring. Preserve stable IDs, source coverage, and a single authoritative script.

Generated files and authored native files have distinct ownership. Do not maintain two independently edited versions of the same content. See [Ren'Py production](../skills/vn-build-game/references/renpy-production.md) and the [project contract](../skills/vn-direct-project/references/project-contract.md) for implementation and migration details.

## Review and acceptance

The [quality gates](../skills/vn-direct-project/references/quality-gates.md) define each stage's prerequisites. Structural checks, editorial review, actual visual/audio inspection, runtime behavior, and human playtesting establish different things.

- Preserve the original source. Review every imported unit and document supported treatment of suspicious text; a matching hash can still preserve an extraction or editorial problem.
- Inspect actual frames and continuous scenes, and listen to actual sound. Signal measurements alone do not establish a listening review.
- Exercise core interactions as reader tasks on each claimed layout. Automatic traversal alone does not establish a continuous-scene review.
- Perform reviews before recording them. Retain methods, observations, and current supporting evidence; invalidate affected acceptance when content changes.
- Bind engine execution records to the actual Ren'Py SDK, version, and documented origin. A successful unrelated command cannot establish engine verification.
- Test the built package. Release freezing needs current build and playtest evidence, plus real distribution files; bare HTML readers cannot substitute for a Ren'Py export.

A first complete implementation remains a candidate until substantive review and supported refinement are complete. A bounded state check does not prove exhaustive path coverage. An internal candidate may lack human feedback, with that status stated explicitly; required editorial, perceptual, and runtime checks still apply. If those cannot be performed, preserve a review candidate and its unfinished work. Public release requires the stronger release gate and separate publication authorization.

There are no universal production-time, asset, expression, voice, branch, or revision quotas. Use the actual work and observed experience to decide where more production is needed.

## Development and tests

Run the portable test suite from the repository root:

```sh
python -m unittest discover -s tests -v
```

Keep changes focused and update the relevant documentation when a command or project contract changes. For tool changes, run the affected tests and the portable suite. For engine or reading-UI changes, also exercise the actual Ren'Py runtime paths affected by the change.

### Optional engine integration check

`tests/engine_smoke.py` creates an original disposable fixture and uses a real installed SDK. Check its arguments with:

```sh
python tests/engine_smoke.py --help
```

Supply:

- `--engine <absolute-renpy-executable>`: the launcher in a complete SDK.
- `--project <empty-directory>`: a new disposable fixture location.
- `--engine-provenance <existing-json>`: an existing record containing `engine: "renpy"`, the actual SDK `source`, and the `verification` performed on its origin.

The test copies that provenance record; it does not invent one. On a verified Linux environment with SDL offscreen video and working OpenGL, add `--headless`. Add `--build` to exercise Linux distribution building. The SDK and platform dependencies are not bundled or downloaded by the test.

Inspect the resulting logs, screenshots, and built game. These checks establish their tested engineering behavior; artistic quality and human experience require their own reviews.
