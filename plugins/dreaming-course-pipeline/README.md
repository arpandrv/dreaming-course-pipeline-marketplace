# Dreaming Course

Develop teaching stories with characters, tension, imagery and metaphor. Build an overarching narrative set outside a fixed historical time, with a shared landscape that makes threshold concepts memorable. The story can grow through new encounters at familiar places as learning develops, with teaching notes alongside it when useful.

The plugin contains one skill: `$dreaming-course`. It works from your brief, asks useful questions and develops or revises the requested teaching material. You can work through ideas together or ask for a complete draft. Settings, characters and tone adapt to your audience; cultural framing is optional.

## Use it

```text
Use $dreaming-course. I teach introductory programming.
Students can trace recursive calls but lose track of what happens when they return.
Help me develop an engaging, metaphorical story for a 20-minute lesson, with teaching notes separately.
```

Files can provide context. For slides, images or document processing, ask Codex directly using the tools available in your environment. This plugin supplies teaching-design guidance and has no production helpers or runtime dependencies.

The Dreaming Story approach uses narrative form in a new context: caring for learning. Develop a place, a shared metaphor and animal characters with the lecturer, adapting them to the teaching situation. Actions and environmental processes suggest learning behaviours without spelling out the indicators. Supplied guides and the optional Dharawal library are working models for construction, pacing and metaphor; generated stories do not need source acknowledgments by default. The writing aims for an adult voice with room for imagination and interpretation.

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

The package and marketplace identifiers retain their original names so existing installations can update. Version 0.3.2 incorporates the Building Stories guidance on timeless settings, shared metaphors, animal characters and stories that grow with learning within the single `$dreaming-course` skill.
