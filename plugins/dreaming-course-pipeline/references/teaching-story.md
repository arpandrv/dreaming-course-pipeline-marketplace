# Story-led teaching from a lecturer's answers

## Establish the learning problem

Use the lecturer's account of students' thinking, errors, prior knowledge and desired change. Optional materials can support factual detail but cannot replace those answers. A topic or slide heading is not itself a confirmed threshold concept. If the brief is unclear, ask the lecturer rather than reverse-engineering a concept from a deck.

Explain the mechanism learners need to grasp, and what evidence would show they grasp it. Choose an analogy by how its actions work, not shared words. Record story action -> academic operation and where the comparison breaks. "Cooperation" does not explain MVC; a loop is not automatically recursion.

## Co-create a Living Story

Start once there is enough teaching intent for the next meaningful decision; do not finish an exhaustive interview before writing anything. Default to building the story in short episodes with the lecturer. If they explicitly request a complete draft, supply a clearly provisional whole draft using supplied constraints and labelled assumptions, then invite revision. A detailed brief avoids repeated questions but is not itself agreement to every new story choice.

For each episode:

1. Briefly connect the next decision to the learning difficulty or conceptual shift. Ask ONE focused question about a challenge, action, discovery or consequence. Weave relevant character perspectives into that question rather than asking a list of questions. Offer at most two or three possibilities if help is needed, labelled as suggestions.
2. Use the answer to write one short provisional passage with actual events and consequences. Show it as a proposed addition/revision, separate from the agreed story, and ask what to keep, change, remove or add. Wait; do not write later episodes or decide major meanings for participants.
3. Incorporate clear acceptance or requested edits. After meaningful accepted changes show **Living Story**: the continuous agreed narrative so far, followed where useful by a brief **Course connection** and ONE **Next question**. Keep unreviewed edits visibly provisional. Silence, an unanswered suggestion or "interesting" is not agreement; clear natural-language acceptance is enough.

Preserve earlier agreed choices and bring characters, consequences and unresolved challenges back when useful. New input about an existing event should usually revise it, not append a disconnected episode. If an edit changes the concept or later consequences, explain the affected parts and review those changes without discarding the rest. Keep the Living Story in the conversation; if saving is requested, reuse story.md with pending proposals clearly separated. Do not create a new state system or mandatory files.

Match scope to the request. A single-concept lecture story need not cover the whole course. For a course-wide story, group the meaningful learning transitions rather than making one episode per week or outcome; four to six stages can be a useful proposal, not a requirement. Preserve supplied learning outcomes, assessments and course requirements; identify missing or conflicting information instead of inventing requirements or silently changing them.

## Place and represented perspectives

Ask about place and whose perspectives matter only when it would improve the story. Use the actual agreed setting; do not assume Darwin or transfer cultural knowledge between Countries. If participants want groups represented, let them choose their characters and explain what each contributes, notices or struggles with. Offer choices when asked, not assigned identities. Record group -> character -> participant-created role, and give each agreed group a meaningful contribution across the story. An absent group has not approved a portrayal; label it as proposed for their review. Where several people are contributing, do not treat one person's preference as everyone's consent.

Animals and participant-chosen "course totems" are optional contemporary narrative devices, not traditional totemic relationships or Indigenous cultural meanings. A river, human character or other device can work equally well. Never impose a fixed cast or require group selection before an ordinary lecturer can begin.

## Reach an ending

For a short standalone story, roughly 400–600 words is a useful default, adjusted to the lecturer's scope; this is not a limit on a lecture or presenter script. Near the agreed length, check the conceptual journey, relevant learning goals and represented perspectives. Ask what the characters should carry forward and co-create a resolution that revisits earlier choices rather than introducing a new theme. Show the whole story for final review, then lightly edit for flow without adding new events or meanings. Stop when the requested journey is complete; extend only if requested. Do not silently compress approved content to meet a word count.

## Write a usable lecture, not just a story preface

Build the requested teaching experience: motivating problem, narrated events where useful, prediction/discussion, conceptual explanation, practice/transfer and a check against the initial misconception. Supply expected student answers and presenter transitions. The lecture can be delivered orally or as text without slides.

For a narrative, give the agreed characters or central story device a purpose, obstacle, meaningful attempted action, consequences, discovery and resolution. Curriculum should happen through those events, not through curriculum headings or simply renaming concepts as animals. Keep the continuous story readable on its own; put technical mapping, expected answers and teaching notes alongside it. Let causality and technical understanding determine length.

Fictional dialogue and thought bubbles are allowed. When depicting a full story in images, ensure visible captions/dialogue carry it; do not hide the actual story in presenter notes while generating one-line quote cards. Several sentences per scene are usually needed; divide scenes for readability. A prompt-only request needs no image tool, OCR, renderer or original deck.

Provide an explicit bridge between events and the concept and explain limitations. Use prediction questions whose answers depend on the mechanism, not merely the moral. For MVC distinguish state/rules, presentation and input handling according to the course variant; for recursion demonstrate smaller subproblems, a base case and returning. Check relevant subject facts rather than assigning arbitrary labels to characters.

Before calling an analogy successful, ask whether a learner could predict what happens when an input or decision changes. Efficiency comparisons need a defined task, input size and measure of work, not just "fast flow". A stack analogy must show actual last-in-first-out operations; depth or layers alone do not establish that. Flag a supplied example's technical weakness and propose an educational correction for review. Never silently rewrite a cultural source to make an analogy fit.

## Cultural provenance

Uploaded example stories and prompts can inform structure, pacing, recurring characters and curriculum integration. They are not cultural authority or permission to reuse cultural content. Do not copy their wording, claimed Elder endorsement, historical framing or cultural meanings into our story. This plugin must not claim it was developed or approved by Elders merely because a reference prompt says that about itself.

Bundled Dharawal transcriptions are optional attributed references. Read the index and any selected text fully; use actual source events faithfully without treating them as a quota or automatically converting them to technical allegory. Record permissions/source-use uncertainties. Bundling is not unrestricted authorization.

Original educational fiction is allowed; label it "Original educational story" in the story/deliverable, not authentic Dreaming, inherited teaching or real elders' testimony. Keep curriculum facts, participant ideas, invented story devices and explicitly approved cultural information distinguishable. Attribute approved cultural material to its source and Country and respect its permitted use; public availability alone is not permission. If cultural authority is unclear, leave space for information approved by the relevant Custodians and continue with clearly contemporary educational fiction. Do not reproduce restricted or confidential material, invent ceremonies or sacred meanings, or imitate named Indigenous artists. Use specific visual directions (landscape, colour, texture, composition) rather than one generic Aboriginal-art style.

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
