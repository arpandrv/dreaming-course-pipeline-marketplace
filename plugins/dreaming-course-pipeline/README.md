# Dreaming Course

Develop teaching stories with characters, tension, imagery and metaphor. Explore difficult concepts and caring for learning through a narrative that can stand on its own, with discussion and technical explanation alongside it when useful.

The plugin contains one skill: `$dreaming-course`. It works from your brief, asks useful questions and develops or revises the requested teaching material. You can work through ideas together or ask for a complete draft. Settings, characters and tone adapt to your audience; cultural framing is optional.

## Use it

```text
Use $dreaming-course. I teach introductory programming.
Students can trace recursive calls but lose track of what happens when they return.
Help me develop an engaging, metaphorical story for a 20-minute lesson, with teaching notes separately.
```

Files can provide context. For slides, images or document processing, ask Codex directly using the tools available in your environment. This plugin supplies teaching-design guidance and has no production helpers or runtime dependencies.

The Dreaming Story approach uses narrative form in a new context: caring for learning. Supplied guides and the optional Dharawal library can serve as models for story construction, pacing and metaphor. Adapt those patterns to the teaching situation, acknowledging a particular source when used. The writing aims for an adult voice with room for imagination and interpretation.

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

The package and marketplace identifiers retain their original names so existing installations can update. Version 0.3.1 strengthens narrative, metaphor and adaptable story models within the single `$dreaming-course` skill.
