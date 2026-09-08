# Story-led teaching from a lecturer's answers

## Establish the learning problem

Use the lecturer's account of students' thinking, errors, prior knowledge and desired change. Optional materials can support factual detail but cannot replace those answers. A topic or slide heading is not itself a confirmed threshold concept. If the brief is unclear, ask the lecturer rather than reverse-engineering a concept from a deck.

Explain the mechanism learners need to grasp, and what evidence would show they grasp it. Choose an analogy by how its actions work, not shared words. Record story action -> academic operation and where the comparison breaks. "Cooperation" does not explain MVC; a loop is not automatically recursion.

## Write a usable lecture, not just a story preface

Build the requested teaching experience: motivating problem, narrated events where useful, prediction/discussion, conceptual explanation, practice/transfer and a check against the initial misconception. Supply expected student answers and presenter transitions. The lecture can be delivered orally or as text without slides.

For a narrative, use named characters, a purpose, obstacle, meaningful attempted action, consequences, discovery and resolution. Let causality and technical understanding determine length. Do not force a fixed number of scenes, one concept, a set animal cast or a particular location. Suggest place/characters that suit the lecturer's setting and preferences.

Fictional dialogue and thought bubbles are allowed. When depicting a full story in images, ensure visible captions/dialogue carry it; do not hide the actual story in presenter notes while generating one-line quote cards. Several sentences per scene are usually needed; divide scenes for readability. A prompt-only request needs no image tool, OCR, renderer or original deck.

Provide an explicit bridge between events and the concept and explain limitations. Use prediction questions whose answers depend on the mechanism, not merely the moral. For MVC distinguish state/rules, presentation and input handling according to the course variant; for recursion demonstrate smaller subproblems, a base case and returning. Check relevant subject facts rather than assigning arbitrary labels to characters.

## Cultural provenance

Bundled Dharawal transcriptions are optional attributed references. Read the index and any selected text fully; use actual source events faithfully without treating them as a quota or automatically converting them to technical allegory. Record permissions/source-use uncertainties. Bundling is not unrestricted authorization.

Original educational fiction is allowed; label it "Original educational story" in the story/deliverable, not authentic Dreaming, inherited teaching or real elders' testimony. Do not invent ceremonies or sacred meanings or imitate named Indigenous artists. Use specific visual directions (landscape, colour, texture, composition) rather than one generic Aboriginal-art style.

## Optional visual plan

Only create image_prompts.md or a slide plan if requested. The lecture/script itself needs neither. Use stable scene/slide IDs and a sequence/order chosen for the new lecture; an original deck is not required.

For each requested illustration record:
- Scene/slide ID and position in the new lecture.
- Exact visible text (narration/dialogue/labels to print).
- Presenter narration (not printed).
- Concept connection and purpose (planning only).
- Character bible if recurring characters are depicted.
- Visual direction (scene/layout, not extra caption text).

Send only visual direction, character designs and exact visible text to image generation. Render approved words verbatim once; never print planning fields, notes or duplicated labels. Maintain character continuity and useful safe margins. Do not turn word counts into a substitute for a coherent explanation.

For a standalone deck, slide_plan.md lists ALL final slides in order, titles, exact visible content, notes and optional selected image IDs. It may include editable text/diagrams; not every slide needs generated artwork.

## Explicit augmentation only

Use original-source anchors ONLY when the lecturer explicitly asks to insert new slides into an existing deck. A context attachment is not such a request. Preserve original slides/order/notes and confirm target positions.

For this optional mode, image_prompts.md uses consecutive "## N. Title" headings and backtick-valued single-line fields: Placement, Insert before source, Insert before slide, Narration, On-slide story text, Concept connection, Character bible, Visual direction (format "- **Field:**" then the value). Also save insertion_plan.json:
- sources: [{source, slide_count}], with actual original counts.
- insertions: [{id, source, insert_before_slide, sequence, frame, frame_count, story_text, narration, concept_connection, character_bible, visual_direction}].
- IDs start at 1; each sequence is contiguous at one actual 1-based original anchor with frames 1..frame_count. Use full passages/scripts, at least 35 words for this narrative insertion template.
- Run scripts/validate_insertions.py only in this explicit mode, not for lectures, standalone decks or prompt-only work.

Revise affected content with the lecturer. Image-only feedback leaves story/narration unchanged unless requested; regenerate only the selected image. Keep optional production decisions separate from content approval.
