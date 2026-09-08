---
name: dreaming-course-build-pptx
description: Create an explicitly requested PowerPoint from a reviewed lecturer-led plan, or augment an existing deck only when asked, preserving sources and verifying the result.
---

# Optional PowerPoint output

Read ../../references/pipeline-contract.md. Require an explicit PowerPoint request and reviewed lecture content/slide plan. No source deck, processed-files flag or generated images are mandatory. Images, if used, must be the reviewed current candidates.

Use ../dreaming-course-preflight/SKILL.md only for the actual missing assembly/QA tools. Read ../../references/powerpoint-rendering.md and ../../references/execution-permissions.md when rendering.

## Choose the requested output, not the old workflow

For a new lecture deck, create slide_plan.md from the reviewed lecture if not already present: complete slide order, titles, visible content, presenter notes, questions/answers and optional image IDs. Do not invent source anchors. Use python-pptx for editable text/layouts and embed accepted artwork only where planned. Preserve the full story and conceptual explanation; avoid recreating every slide as generated art.

For explicitly requested augmentation, inspect the actual source deck and approved insertion_plan.json. Run scripts/validate_insertions.py, then add reviewed insertion slides to a copied original using stable original slide identities. Preserve original order, notes, masters and relationships. Never infer augmentation merely because a deck was uploaded for context. Check round-trip feature fidelity; do not silently flatten editable originals. Multiple decks default to separate outputs unless merging is explicitly requested and supported. PDF original pages are non-editable images and must be disclosed as such.

Match requested dimensions; preserve image aspect ratio without clipping important text. Save to the chosen output folder without overwriting originals or earlier deliverables. Put approved presenter narration in speaker notes.

## Verify and return

Check slide count/order against the actual chosen plan, complete visible wording, notes, images and valid package relationships. For augmentation also check original-to-final mapping and original visual fidelity. Render with Windows PowerPoint COM, Mac AppleScript or Linux LibreOffice as documented and inspect final slides. Do not claim visual QA if no renderer is available; report the limitation, preserving any structurally verified output for review.

Record QA evidence, selected images, output paths and relevant tool versions in qa_report.md. Fix assembly defects; return substantive content/image changes to lecturer review. Deliver the requested deck and limitations. Do not trigger another workflow.
