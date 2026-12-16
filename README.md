<div align="center">

# Novel Visual Studio

**Visual novels shaped by the stories they tell.**

An AI production workflow for turning complete novels into Ren'Py visual novels,<br>
with art, sound, and interaction designed around each story.

[![Engine: Ren'Py](https://img.shields.io/badge/engine-Ren%27Py-8b5e3c?style=flat-square)](https://www.renpy.org/)
[![13 production skills](https://img.shields.io/badge/workflow-13%20skills-43676b?style=flat-square)](skills/)

[Get started](#get-started) · [How it works](#how-it-works) · [Documentation](#documentation) · [Contribute](#contributing)

</div>

---

Novel Visual Studio guides an AI agent through the full adaptation process: close reading, creative direction, scriptwriting, art and audio production, scene staging, testing, and delivery.

Every project begins with the novel's characters, voice, atmosphere, and structure. Those qualities shape the game's visual language, interactions, and pacing. A quiet collection of letters and a lively ensemble story should lead to different creative decisions.

## What it brings to your project

- **A direction of its own.** Develop and compare treatments for the actual story, including its art, typography, sound, and interface.
- **Care for the whole work.** Preserve character relationships, narrative voice, meaningful details, and ambiguity throughout the adaptation.
- **Scenes that work together.** Coordinate character performance, composition, music, effects, and reading rhythm in the playable game.
- **Room to refine.** Review the complete experience, fix observed weaknesses, and keep an editable project that can grow over multiple sessions.

One project director coordinates twelve specialist skills. A character designer traces the cast through the whole book and decides when to use portraits, illustrated scenes or an unseen presence. An interface designer carries the story’s visual identity from the title through reading, history and return. You provide the novel and your intentions; the director organizes the production work.

## Get started

### 1. Open the project in Codex

Clone this repository, or choose **Code → Download ZIP** on GitHub, then open the folder in Codex.

```sh
git clone https://github.com/ArabesE/novel-visual-studio.git
```

### 2. Bring the complete novel

Attach the source or give Codex its file location. Add any preferences you already have: game language, target devices, artistic intentions, or available resources. You can also supply an existing adaptation to continue improving it.

### 3. Start with the director

Paste this request:

```text
Read skills/vn-direct-project/SKILL.md and use Novel Visual Studio to adapt
the supplied complete novel into a finished Ren'Py visual novel.

Develop the art, interaction, sound, and staging from the work itself.
Use subagents for independent specialist work throughout production. Create
the game in a separate project folder, review and refine the complete
experience, and deliver the playable build with its editable source.
```

If you already have the plugin enabled, invoke **`vn-direct-project`** with the same brief. To resume later, provide the game project's location and ask the director to continue from its saved progress.

The workflow uses the image, audio, and build tools available to your agent. See the [setup requirements](docs/development.md#requirements) for what production needs. Plugin instructions are in English; the game and your conversation can use the languages you choose.

## How it works

| Stage | What happens |
| --- | --- |
| **Read** | Understand the complete work, its characters, structure, and distinctive voice. |
| **Design** | Develop an artistic direction and reading experience grounded in the story. |
| **Adapt** | Shape the whole work into scenes while preserving its meaning and dramatic structure. |
| **Rehearse** | Build a playable sample that tests ordinary reading and the hardest creative challenge. |
| **Produce** | Create the actual art and sound, stage the scenes, and integrate the complete game. |
| **Refine & deliver** | Review continuous play, repair weaknesses, and test the final Ren'Py packages. |

These stages inform one another. A scene that reveals a problem can send the work back to its script, artwork, sound, or interaction design. The aim is a coherent finished experience, with the same care given to quiet passages and dramatic highlights.

## What you receive

A completed production includes:

- **A playable Ren'Py game**, packaged for the targets that were actually built and tested.
- **An editable project**, with game scripts, production assets, and available source materials.
- **A path to keep working**, with creative decisions, progress, and review findings preserved in the project.

The first complete build enters review and refinement before final delivery. The workflow keeps actual playtesting, visual review, and listening at the center of that process.

## Documentation

| Guide | Use it to… |
| --- | --- |
| [Project director](skills/vn-direct-project/SKILL.md) | Start or resume an adaptation. |
| [Developer guide](docs/development.md) | Set up the tools, explore the skills, and run tests. |
| [Project format](skills/vn-direct-project/references/project-contract.md) | Understand how scripts, assets, and project state fit together. |
| [Quality review](skills/vn-direct-project/references/quality-gates.md) | See what each production stage needs before it is complete. |
| [Research foundations](skills/vn-direct-project/references/research-foundations.md) | Explore the craft and production references behind the workflow. |

## Contributing

Ideas, bug reports, and improvements are welcome. [Open an issue](https://github.com/ArabesE/novel-visual-studio/issues) with the problem you encountered and the result you expected, or propose a focused change. See the [developer guide](docs/development.md#development-and-tests) for the checks to run when changing the tools.
