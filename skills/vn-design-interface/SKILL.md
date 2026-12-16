---
name: vn-design-interface
description: Create a visual identity for a novel's interface, from typography and composed screen alternatives to working Ren'Py screens. Use during direction and production, when default menus survive, or when reading, title and utility screens feel unrelated to the work.
---

# Give the interface a point of view

Own `direction/interface-design.md`, the screen studies, interface resources and the agreed Ren'Py presentation files. Read the [contract](../vn-direct-project/references/project-contract.md), [gates](../vn-direct-project/references/quality-gates.md), [creator cases](../vn-direct-project/references/research-foundations.md), actual source passages, project language, devices and existing screens. [Experience design](../vn-design-experience/SKILL.md) owns reader tasks and behavior. [Visual direction](../vn-develop-visuals/SKILL.md) owns the shared art language. Agree on presentation files with [engineering](../vn-build-game/SKILL.md) before editing.

## Find an organizing idea

Infer who addresses the reader, what they know, the distance to the narrator, recurring forms, the material world, emotional changes and how the prose occupies time. Select specific textual evidence and translate it into spatial, typographic and interaction decisions. Explain how a reader should experience them and what would falsify the idea.

For example, a work that repeatedly corrects its narrator might put revisions in a margin and allow the reader to revisit earlier wording in history. A story about waiting might let the available space around a line change while the controls stay still. Test whether these choices preserve the original knowledge order and reading rhythm. Discard a metaphor that requires invented story content. Quiet typography and familiar controls can carry a strong identity.

## Compose alternatives and follow them into use

1. Sketch the key flow with experience design. Allocate image, text, focus, negative space and persistent actions before ornament. Use the project's longest names, punctuation, actual scripts, dense passages, illustrations and small layouts.
2. Join the director's existing comparison. Render different ways of organizing the same passage and a related utility task, such as locating a remembered line and resuming. Show how each proposal extends from the title to reading and interruption. A color swap or a mood board alone leaves this question open.
3. Hide the title and replace the backdrop temporarily. Which decisions in hierarchy, lettering, spacing, controls or transitions still express the source? Compare against the neutral scaffold. If another book could take over with just a new wallpaper, test a more specific structure. Judge by the reading effect, never by decorative density.
4. Choose from observed results. Preserve the actual comparisons in `direction/style-validation.md` through its visual lead. In your interface document define type roles and fallback fonts, grid and scaling, shapes, materials, icons, color and contrast roles, movement and reduced motion. Cover idle, focus, selected, disabled and error feedback where applicable. Express choices through shared styles and reusable components.
5. Carry the system through title/start/continue, dialogue, narration, choices, history, save/load slots, settings, confirmations, chapter transitions, credits and return as applicable. Check empty and populated states. Preserve conventional labels and reliable focus. Reveal-dependent changes must follow real story state on rollback, load, replay and a fresh start. Avoid leaking future content through thumbnails, labels or accessibility text.

## Build and inspect the real flow

Produce interface assets, working screen definitions and styles. Use [art production](../vn-produce-art/SKILL.md) for assigned illustrations and exports. Keep text live and localizable. Preserve essential Ren'Py screen IDs, reading controls and input behavior. Have one owner edit each file. Recompilation must preserve the chosen presentation. Identify the implemented source paths in the project contract. Never edit generated story files to style the interface.

In the slice, run title → ordinary reading → a populated secondary screen → return. Check a busy scene, long text, a real save, focus and enlarged type at the smallest claimed layout. Observe how players find the control, recognize their place and recover. Revise obscured art, lost hierarchy, broken focus or generic fallback screens. Extend the review to all shipped surfaces and transitions before marking the full interface designed.

Save current captures and concrete observations for [review](../vn-review-game/SKILL.md). Distinguish design studies from engine captures. Keep required implementation or inspection open if tools are missing. A front cover, a stylesheet or a successful click cannot establish full interface quality.
