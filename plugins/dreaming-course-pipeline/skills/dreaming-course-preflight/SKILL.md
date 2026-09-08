---
name: dreaming-course-preflight
description: Check only the local tools needed for a specifically requested file extraction, image check or PowerPoint export; lecture conversations need no setup.
---

# Optional tooling check

Read ../../references/pipeline-contract.md and ../../references/execution-permissions.md. This is not the entry step for teaching design. If invoked without a concrete technical operation (including from an older install guide), read ../dreaming-course/SKILL.md and begin the lecturer conversation. Do not ask for files or install a tool stack.

## Reuse, then check only what is needed

First use already available readable text, file support or installed runtimes. Locate working Python only if the operation needs it; bundled workspace dependency discovery may supply it. Conversation, Markdown drafting and already readable attachments require no packages.

For missing packages, create/reuse a dedicated virtual environment rather than modifying Codex's managed runtime. Use platform-appropriate Python discovery and normal permissions for venv creation, package installation and network access. If Python itself is missing, explain the specific operation requiring it and use an approved platform installer when available; do not install system package managers implicitly.

The requirements.txt is a menu of optional capabilities, not an all-or-nothing prerequisite. Run scripts/check_dependencies.py with --packages followed by ONLY needed package names, e.g. --packages python-pptx or --packages PyMuPDF. Use --install-missing only for that same selection after required permission. Check pip consistency and actual imports after installation, then retry the requested operation. Do not upgrade unrelated working packages.

Typical selections:
- PPTX text/notes: python-pptx (pip resolves lxml/Pillow dependencies); no renderer required.
- PDF text/pages: PyMuPDF.
- DOCX: python-docx. XLSX: openpyxl; pandas only for actual table processing.
- HTML: beautifulsoup4 or trafilatura as needed.
- Image dimensions: Pillow. numpy/OpenCV only if an actual check needs them.
- OCR: paddleocr and paddlepaddle>=3.0 only for unreadable image text needing OCR; obtain model downloads with normal network permission.
- PPTX assembly: python-pptx and Pillow; renderer only for requested visual export/QA.

## Rendering when required

Read ../../references/powerpoint-rendering.md for an actual slide render:
- Windows: installed Microsoft PowerPoint + pywin32 COM, explicit COM initialization, scoped outside-sandbox execution.
- macOS: installed PowerPoint + osascript/AppleScript and macOS Automation permission.
- Linux: LibreOffice Impress headless -> PDF -> PyMuPDF, approved package-manager installation only if needed.

Record verified interpreter/packages and render route in the technical artifact's notes or existing project state. No global dependencies_verified flag is needed for lecture drafting. A renderer failure blocks that render, not the lecturer conversation.

Return to the requesting helper or lecturer with the operation result. Never automatically start setup, organize or another stage.
