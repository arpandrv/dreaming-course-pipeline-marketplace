# Dreaming Course — lecturer-led teaching design

Start with a conversation, not a PowerPoint upload. The lecturer explains what they teach, where students struggle and what change in understanding matters. The skill asks focused follow-up questions and develops the lecture from those answers.

Slides, PDFs and readings are optional context. They do not automatically identify threshold concepts or trigger file conversion, image generation or slide insertion. A lecture outline, full teaching story, script, questions or activities can be the finished result. Images and PowerPoints are optional, requested outputs.

The existing package/repository name remains dreaming-course-pipeline so current installations can update.

## Install in Codex

Run these as two separate commands in your operating system terminal (Linux terminal, macOS Terminal, or Windows PowerShell), where the Codex CLI is installed. They are shell commands, not messages to paste into a chat.

```sh
codex plugin marketplace add arpandrv/dreaming-course-pipeline-marketplace --ref main
codex plugin add dreaming-course-pipeline@dreaming-course-pipeline-marketplace
```

The first registers this GitHub marketplace; the second installs its plugin. The repository is not automatically available by searching the default public marketplace.

For an existing installation:

```sh
codex plugin marketplace upgrade dreaming-course-pipeline-marketplace
codex plugin add dreaming-course-pipeline@dreaming-course-pipeline-marketplace
```

Open a new Codex conversation afterward. Select the plugin, or send:

```text
Use $dreaming-course to help me develop a lecture.
Ask me about my students, what they struggle with, and the ideas they need to understand.
```

No attachment is required. An example with context:

```text
Use $dreaming-course. I teach introductory programming.
Students can follow examples but cannot explain why the solution works.
These slides are background context only. Ask me questions before designing the lecture.
```

## If installation fails

- If the terminal says codex is not found, the CLI is unavailable on that machine or is not on PATH. Installing a desktop application elsewhere does not establish the CLI in this Linux/SSH/WSL shell.
- Check `codex plugin --help`. If the plugin subcommand is missing, use a Codex installation/version that supports plugins; do not repeatedly retry an unsupported command.
- If the plugin is not found, check that the first marketplace-add command succeeded. Run `codex plugin marketplace list` and `codex plugin list` in the same environment, then use the full plugin@marketplace identifier above. Refresh an older snapshot with the upgrade command.
- Installation in one device, OS user or remote terminal does not prove availability in a different Codex environment. Share the exact command/error (without credentials) if the problem persists.
- This package does not supply an account, model license or image capability. The assistant must already be authenticated through its supported setup.

These commands match the inspected Codex CLI. See the [official plugin documentation](https://learn.chatgpt.com/docs/plugins) for platform guidance. This release packages Codex skills; it does not install in Claude automatically or switch model providers.

## How it behaves

1. Ask one or two relevant questions and wait, using answers already given.
2. Clarify the learning difficulty, candidate threshold concept, misconception and evidence of understanding with the lecturer.
3. Co-write the requested lecture/story/script/activities. For a story, choose what happens next together, review a short provisional episode, then update the continuous Living Story. No fixed questionnaire or mandatory slide structure.
4. Make illustrations, prompts or a deck only when requested. A standalone lecture needs no original slide anchors.

The story returns to earlier decisions and their consequences, checks the analogy's technical mechanism, and reaches a co-created ending. A short standalone story can aim for 400–600 words; a lecture is not limited to that length. You can explicitly ask for a complete provisional draft instead of working episode by episode. Place, animal characters and represented groups are optional and chosen with you, not assigned cultural meanings.

Original educational fiction is labelled; the bundled Dharawal transcriptions remain unchanged, optional attributed references. Example stories inform structure and pacing, not cultural authority or permission. This plugin does not claim Elder endorsement. Stories must explain through meaningful events and a clear conceptual bridge, not scenery with slogans. Pending story edits do not silently become final images or slides.

## Optional tools

The main entry skill is `$dreaming-course`. Existing helper names remain usable for specific requests:
- `$dreaming-course-blueprint`: co-write/revise lecture content.
- `$dreaming-course-process`: inspect selected contextual files.
- `$dreaming-course-preflight`: check only tools for an actual operation.
- Setup/organize helpers: optional saved files and reference organization.
- Generate-images/build-pptx helpers: optional production and review.

No automatic chain, global dependency gate or compulsory numbered folders. No Python or Office installation is needed for the teaching conversation. File processing uses only required libraries, e.g. python-pptx for text/notes or PyMuPDF for PDF context. OCR dependencies are only needed when unreadable image text requires OCR.

For actual PPTX rendering: installed PowerPoint with pywin32 on Windows; PowerPoint and osascript on Mac; LibreOffice Impress headless on Linux. A rendering limitation does not prevent writing a lecture. Original files are preserved; source-slide insertion occurs only when specifically requested.

## Validation

From the repository root:

```sh
python -m unittest discover -s tests
```

The insertion validator remains only for explicit source-deck augmentation; it is not run for lecturer interviews, standalone lectures or new decks.
