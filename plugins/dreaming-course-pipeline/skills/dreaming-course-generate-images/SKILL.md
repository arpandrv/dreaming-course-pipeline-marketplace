---
name: dreaming-course-generate-images
description: Generate or revise requested illustrations for a lecturer-reviewed story or lecture, without requiring an uploaded deck or automatically creating a PowerPoint.
---

# Optional illustrations and image review

Read ../../references/pipeline-contract.md and ../../references/teaching-story.md. Require an actual request for images and reviewed scene content, not file-processing flags. Prompt-only requests stop at prompts.

Use the user's available image-generation capability and applicable instructions. If unavailable, provide the requested prompts or report the image-specific limitation; do not stop teaching discussion or install unrelated plugins.

## Generate the requested scenes

Read the current agreed lecture/Living Story and scene prompts, keeping any pending episode or revision out of production unless a partial-draft preview was explicitly requested. Illustrate the agreed events and recurring roles; do not substitute a new plot, invented cultural symbolism or decorative slogans. Use standalone scene order unless explicit deck augmentation was requested. Original anchors and insertion_plan.json apply only to that optional mode.

Send only visual direction, character designs and exact visible text to generation. Do not send the entire blueprint as printable instructions: presenter notes, source identifiers, pedagogical rationale and placement are metadata. Print approved passages once and completely, not slogans in place of the story. Repeat stable character descriptions or use supported reference images.

Save candidates in one images/ folder (reuse an existing project's 04_images/ if present), named scene_001.png or existing stable IDs. Inspect text, meaning, clipping, continuity and requested changes. Use existing image inspection first, Pillow for dimensions if needed, OCR only when genuinely useful. Read ../dreaming-course-preflight/SKILL.md only for missing tools required by a specific check.

Maintain image_manifest.md with scene IDs, prompt reference, current candidate and review status. Agent technical QA is not professor approval. Use bounded retries for generation failures.

## Revise with the lecturer

Show requested scenes in order and ask what should change. For a revision, inspect the current image, original production prompt and feedback. Update only that prompt, preserve unchanged story text/narration/scene placement and recreate just that image. Save new_scene_001.png, new1_scene_001.png, etc. using the same naming family as its original. Keep previous versions and update the manifest's selected file. Review again.

If a revision changes the teaching meaning, bring that change back to the lecturer. Record acceptance and any limitations.

Do not automatically build a PPTX when images are accepted. If the lecturer specifically requested a PowerPoint and approves these images for it, read ../dreaming-course-build-pptx/SKILL.md; otherwise deliver the images and return to the teaching conversation.
