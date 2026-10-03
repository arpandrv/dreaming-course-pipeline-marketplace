# Dreaming Course

Develop stories and lectures that help students understand difficult concepts. Start with what students misunderstand, build a story whose events explain the idea, and check whether learners can apply it.

The plugin contains one skill: `$dreaming-course`. It works from your brief, asks useful questions and develops or revises the requested teaching material. You can work through ideas together or ask for a complete draft. Settings, characters and tone adapt to your audience; cultural framing is optional.

## Use it

```text
Use $dreaming-course. I teach introductory programming.
Students can trace recursive calls but lose track of what happens when they return.
Help me develop a story and a few prediction questions for a 20-minute lesson.
```

Files can provide context. For slides, images or document processing, ask Codex directly using the tools available in your environment. This plugin supplies teaching-design guidance and has no production helpers or runtime dependencies.

The bundled Dharawal stories are optional source material. Adaptations should acknowledge their sources and distinguish new material from source claims.

## Install in Codex

Run these commands in a terminal with the Codex CLI installed:

```sh
codex plugin marketplace add arpandrv/dreaming-course-pipeline-marketplace --ref main
codex plugin add dreaming-course-pipeline@dreaming-course-pipeline-marketplace
```

To update an existing installation:

```sh
codex plugin marketplace upgrade dreaming-course-pipeline-marketplace
codex plugin add dreaming-course-pipeline@dreaming-course-pipeline-marketplace
```

Open a new Codex conversation afterward. If a command is unavailable, check `codex plugin --help` in that environment.

The package and marketplace identifiers retain their original names so existing installations can update. Version 0.3.0 consolidates the teaching guidance into `$dreaming-course` and removes the previous helper skills.
