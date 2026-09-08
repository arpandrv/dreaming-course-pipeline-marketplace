---
name: dreaming-course-process
description: Read or extract selected uploaded teaching files as optional context for a lecturer conversation, without initiating a slide-production workflow.
---

# Read optional context

Read ../../references/pipeline-contract.md. Work on the selected attachment/files only. No source-folder copy, numbered organization, state flags or global preflight is required for read-only inspection.

Use already accessible text/visuals first. If the file's intended role is unclear, ask whether it provides topic context, examples, constraints or a deck they explicitly want edited. Upload alone is not permission to redesign or augment it. Do not assume it identifies threshold concepts.

## Smallest necessary inspection

- PPTX: inspect relevant visible text/tables and speaker notes using python-pptx/lxml when needed. Render only relevant slides whose diagrams/layout matter; read powerpoint-rendering.md and execution-permissions.md for that operation. Do not render every slide just to begin an interview.
- PDF: extract relevant selectable text with PyMuPDF; render/OCR only needed pages with unusable text.
- DOCX: python-docx for relevant paragraphs/tables. XLSX: openpyxl for relevant cells/formulas; do not assume cached formula values are current.
- HTML: existing text or BeautifulSoup/trafilatura as needed; do not automatically crawl linked sites.
- Markdown/text: read directly. Images: inspect directly, OCR only when useful and necessary.
- Unsupported/legacy files: report what could not be read and request a usable excerpt/export only if it matters. Do not rename extensions or guess missing contents.

If tooling is absent, read ../dreaming-course-preflight/SKILL.md for that specific operation, not all dependencies. Preserve original wording in extraction and separate summary/design interpretation from source quotations. Record file/page/slide references and uncertainty in context_notes.md only when saving context is useful. No README or compulsory manifest tree.

Return relevant evidence and the next teaching question to dreaming-course. Do not infer a whole lecture, threshold concept, original-slide anchor or image-generation request from source material alone.
