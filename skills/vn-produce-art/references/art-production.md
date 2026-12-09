# Art production and acceptance

## A useful production brief

| Field | What to specify |
| --- | --- |
| Purpose | The dramatic action, information, relationship, or interface function this asset must support |
| Source | Relevant source units and approved interpretation; ambiguity that must remain |
| Master | Actual approved reference files and versions |
| Variation | What changes, what remains fixed, and why |
| Use context | Background, framing, neighboring characters, text area, light, and animation needs |
| Technical needs | Target dimensions, transparency, format, editability, export, and engine restrictions |
| Acceptance | Identity, performance, composition, file checks, and actual evidence required |

Keep tool requests focused on relevant context. Sending the whole novel can obscure the precise production decision.
Use only reference mechanisms and controls that the actual tool supports.

## Build assets that can perform and be revised

Choose the decomposition from the actual scene production pass before commissioning finished images. Distinguish reusable environments, character performance, significant objects, and event illustrations. Whole-scene CGs are appropriate when their composition serves the event; do not let a sequence of flattened illustrations accidentally become the only way characters can act.

| Production unit | Working method | In-game proof |
| --- | --- | --- |
| Character performance | Approved identity/pose master; controlled changes to gaze, face, hands, or posture; shared canvas and anchors | An ordinary exchange remains readable as speaking, listening, and attitude change; variants do not jump in size or position |
| Environment | Stable geography and lighting; planned foreground/character occlusion; time/state variants when needed | Characters sit, stand, enter, and handle objects coherently within the actual text-safe area |
| Event CG | Rehearse setup, decisive action, response, and aftermath; select whole images, aligned edits, inserts, or layers for the required changes | The displayed state corresponds to the current beat, including after an irreversible event |
| Significant object | Preserve distinctive attributes, scale, ownership, location, and before/after state; plan close-ups or hand contact when important | The object is recognizable when introduced or used, with no premature disclosure and no UI occlusion |

For reusable performance, preserve a real layered source when the tool supplies one. Separate compatible body/face/hand/prop components on a common coordinate system and export usable transparency. In Ren'Py, `layeredimage` and image attributes can compose these states; whole-image variants remain valid when layers are unavailable or a pose changes substantially. Read the installed version's [layered-image documentation](https://www.renpy.org/doc/html/layeredimage.html) before implementing. Avoid manufacturing every possible attribute combination: produce those the authoritative scenes need.

For generated art, use approved references and constrained edits; inspect them before continuing. A flattened PNG is a useful master but does not contain editable drawing layers. Record its actual limitations, preserve it, and use aligned targeted edits or produce the missing separable component through supported tools. Cropping a seated person cannot supply an absent hand action; camera movement cannot supply a missing object. Escalate an unsolved performance to a new pose, insert, or deliberate restaging.

Integrate a rough sequence before final rendering. Test the intended actor and object with actual dialogue panes, including enlarged text, then refine and export. Annotate must-remain-visible regions in the existing art brief; check those regions in each supported layout, not only whether the text fits. Keep an unobstructed inspection view as an optional aid, while ensuring the default presentation carries the intended focal information.

Use [documented production cases](../../vn-direct-project/references/research-foundations.md) for concrete examples of sprite/CG decisions, CG revisions, and object checks. Copy the useful method, not another game's assets or art style.

## Continuity checks

- Identity: body proportions, face structure, hair, distinguishing marks, and age presentation.
- Clothing: construction, accessories, damage, changes across time, and contact with the body.
- Performance: intention, concealed emotion, gaze, gesture, balance, and the listener's response.
- Space: perspective, relative height, seats, floors, doors, exits, occlusion, and movement direction.
- Objects: hand contact, ownership, location, orientation, and story-specific state.
- Information: details a player is allowed to see at this moment, including subjective or misleading perception.

## Efficient production without reducing the work to presets

Prototype the hardest recurring problem before batch generation: seated contact, a distinctive costume, several characters under unusual light, or another actual risk.
When failures repeat, change the reference, decomposition, master, composition, or workflow. Undirected regeneration consumes effort without resolving the cause.
Spend unique illustration effort where a shared asset cannot express the event adequately; maintain a complete baseline for ordinary scenes.
If a difficult gesture carries meaning, solve or deliberately restage it. Do not silently remove it to accommodate a tool.
Use targeted replacements after a change, with dependencies that reach all affected variants and compositions.

## Three distinct acceptance questions

1. Is the actual file readable and technically suitable?
2. Does the asset satisfy artistic direction, provenance, and permitted-use requirements?
3. Does it work with text, other assets, sound, and staging in the intended scene?

Keep evidence for all applicable questions. Passing one does not answer the others.
Update descendant assets, scene references, and reviews after a master change.
Before packaging, identify unused or superseded exports without deleting the user's original source materials.
