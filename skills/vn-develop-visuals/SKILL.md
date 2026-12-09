---
name: vn-develop-visuals
description: Develop a work-specific visual language and character performance direction for a novel adaptation. Use after source analysis to explore art, composition, typography, interfaces, and motion, or when an existing presentation conflicts with the work. Compare substantially different treatments of the same passage and validate actual composed screens before production.
---

# Develop a work-specific visual language

## Read first

- Read the shared [project contract](../vn-direct-project/references/project-contract.md) and [quality gates](../vn-direct-project/references/quality-gates.md). Follow their paths, ownership, statuses, and evidence rules.
- Read `project.json`, relevant source units, `source/coverage.json`, existing direction documents, `script/scenes.json`, and related defects.
- Use [visual decisions and comparisons](references/visual-decisions.md) when defining treatments or evaluating alternatives.
- Use [research entry points](references/research-entrypoints.md) when a production question benefits from outside evidence; then research the particular work's needs.

## Establish the task and available capabilities

- Extract themes, narrative distance, period, place, relationships, language rhythms, recurring images, and emotional changes from the source analysis.
- Separate explicit source facts, supported interpretations, available design freedom, and ambiguity that must remain unresolved.
- If incomplete reading or contradictory character analysis affects a decision, return that dependency to analysis while continuing independent research.
- Honor established user direction. Explain a conflict through a concrete scene and propose a revision grounded in the work.
- Continue reversible exploration and internal reviews under existing authorization; do not require approval for every design step.
- Check actual image creation, editing, layout, preview, and engine capabilities. Do not assume a service or editor exists.
- Keep plugin instructions separate from the project's language: use `project.json` for game text and localization requirements.

## 1. Derive experience goals from the source

1. Select representative opening, ordinary, relationship-changing, climactic, and ending passages. Cover major places, periods, and viewpoints in longer works.
2. For each passage, describe what players should feel, notice, and remain unsure about, including their psychological distance from the characters.
3. Attach source unit IDs to consequential judgments. Replace vague goals such as "premium," "beautiful," or "healing" with observable intended effects.
4. Explain when exuberance, density, ornament, roughness, simplicity, or quiet serves this work. Do not treat any aesthetic as universally superior.
5. Identify facts the presentation must not reveal yet: identities, injuries, spatial connections, mistaken perceptions, or unfamiliar objects.
6. Turn world-specific details into research questions about lived environments, clothing, work, local light, materials, and reading practices.
7. Assign references a precise purpose, such as composition, material, period, performance, or typography. Search beyond games with a matching genre label.

## 2. Compare substantially different treatments

1. Present the same passage in at least two plausible treatments that would change the reading experience.
2. Vary viewpoint, composition, representational material, or the relationship between text and image. A palette or filter swap alone is insufficient.
3. Record each treatment's source evidence, expected benefit, possible loss, production burden, and suitable contexts.
4. Compose characters, environment, text, and interface into complete screens. Include short staging and sound sketches when the available tools permit.
5. Use a passage that exposes the differences. A conflict-free landscape or promotional cover cannot validate dialogue or character direction.
6. Compare preservation of characterization, humor, narrative voice, uncertainty, and reading rhythm, using comparable prototype fidelity.
7. Record why a treatment was selected or rejected. Combine compatible findings or replace the candidates when none fits.
8. Form rules for this work. Do not turn the selected result into a genre preset for unrelated novels.

## 3. Define character appearance and performance

1. Establish identity continuity through silhouette, body proportions, apparent age, facial structure, hair, and other relevant traits; retain source ambiguity where needed.
2. Describe self-presentation, how others perceive the character, concealed feelings, and differences across relationships.
3. Derive posture, weight distribution, gesture, gaze, personal distance, and use of clothing from those distinctions.
4. Design the required speaking, listening, hesitating, deflecting, restrained, and fatigued performances. Use the whole body when a facial change is insufficient.
5. Organize variation by context: solitude and company, ordinary life and crisis, earlier and later development. Explain the connecting identity.
6. Record relative heights, scale, gaze levels, and contact with people or objects for compositing and scene direction.
7. Check whether age, occupation, culture, or physical traits have become shorthand stereotypes. Return to the individual and the source.

Choose a sustained character-presentation method before full art production. For dialogue-heavy work, prototype reusable backgrounds with portraits or character sprites alongside any proposed full-scene treatment. Compare speaker recognition, listener reactions, changes of attitude, and revision cost over an actual exchange. Define when ordinary performance gives way to event CGs, object inserts, or a deliberate offscreen view. A portrait is one possible method; the required outcome is legible attribution and adequate performance throughout ordinary reading. A character's face baked into a background does not automatically provide those functions.

## 4. Define a complete visual grammar

- Color: specify value, saturation, light relationships, accents, and changes across the work while preserving text readability.
- Material: define line, brushwork, photographic treatment, grain, and texture, including intentional exceptions.
- Space: define perspective, figure-to-environment scale, depth, negative space, occlusion, and focal hierarchy.
- Text: decide where dialogue-box, full-screen, subtitle, letter, or other reading forms serve the source.
- Typography: verify the actual game's scripts, punctuation, long names, fallback glyphs, paragraph density, and allocation of attention between image and text.
- Interface: include title, settings, saves, history, chapters, credits, and endings. Keep controls discoverable within the chosen visual language.
- Motion: explain what movement, transitions, camera changes, distortion, flashes, and stillness communicate. Define equivalent information under reduced motion.
- Development: let rules evolve with relationships and narrative phases while maintaining intelligible continuity.

## 5. Validate the presentation in use

1. Compose real assets or clearly labeled prototypes at target resolutions with actual text lengths and interface elements.
2. Inspect both individual screens and consecutive changes. Check identity, scale, contact, gaze, occlusion, lighting, text safety, and unintended revelations.
3. Run a representative scene in Ren'Py, the required runtime. Browser previews must be actual Ren'Py web exports. A nonplayable composition study can support exploration, but cannot satisfy runtime acceptance.
4. Check ordinary reading as well as a visually exceptional moment; include long text, multiple characters, and difficult spatial relationships where relevant.
5. Verify slow and fast reading, automatic advance, text scaling, input focus, and the project's supported devices and accessibility settings.
6. Save actual screenshots or recordings and describe what was inspected. A written concept is not a verified presentation.
7. If image or preview capabilities are unavailable, complete useful specifications and register the exact missing production or validation work.

Judge whether the visual grammar carries changes of attitude, distance, or knowledge across a sustained passage. If one fixed portrait or a held landscape is deliberate, compare its effect with a plausible alternative and record why it serves the passage. Do not treat consistent paper textures, a period palette, or an attractive asset sheet as proof of character performance. Equally, do not add expression variants or animation merely to reach a quota.

## Deliverables and handoff

- Write `direction/visual-direction.md` with source-based goals, selected grammar, limitations, and production rules.
- Write `direction/character-performance.md` with identity anchors, relationship-specific behavior, body performance, and continuity requirements.
- Write `direction/style-validation.md` with compared passages, treatments, actual evidence, rejected decisions, and remaining defects.
- Record reference provenance and distinguish studying a reference from having permission to distribute it.
- Hand approved direction and version dependencies to `vn-produce-art`, `vn-produce-audio`, and `vn-stage-scenes`.
- Follow the shared-file owner when proposing registry, task, dependency, or scene changes; avoid concurrent edits to shared JSON.

## Acceptance and revision

- Accept a direction only when source reasoning, substantive alternatives, and real composed-screen evidence support it.
- Confirm that identity, relationships, readable text, and information boundaries survive composition and ordinary scenes.
- Confirm that the direction can cover the complete work and product interface with available production capabilities.
- Return a tonal or interpretive failure to analysis; revise local composition or performance when the underlying direction remains sound.
- Invalidate affected assets, scenes, and reviews after upstream changes. Do not preserve acceptance by changing a version label alone.
- Register unresolved work with an owner and evidence needed for completion; "polish later" does not establish acceptance.
