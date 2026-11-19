# Dreaming Course

Develop teaching stories with characters, tension, imagery and metaphor. Build an overarching narrative set outside a fixed historical time, with a shared landscape that makes threshold concepts memorable. The story can grow through new encounters at familiar places as learning develops, with teaching notes alongside it when useful.

Use it with any topic: science, history, art, health, computing, professional practice or another area of learning. The lecturer's subject and learners guide the story; reference examples supply narrative techniques rather than a default curriculum.

The plugin contains one skill: `$dreaming-course`. It starts a guided conversation, explains each step, and asks for your choices before developing the teaching material. Settings, characters and tone adapt to your audience; cultural framing is optional. You can also explicitly delegate choices or request an immediate draft.

## Use it

```text
Use $dreaming-course. I teach history.
Students struggle to understand how different sources can give conflicting accounts of the same event.
Help me develop an engaging, metaphorical story for a 20-minute lesson, with teaching notes separately.
```

### What to expect

1. Identify the learners, what they find difficult, and what you want them to notice or reconsider.
2. Choose the output and scope: a read-aloud story, separate teaching notes, a lecture, or an illustrated presentation.
3. Develop the place, shared metaphor and animal characters together. The assistant asks a few related questions at a time and offers options when you want help.
4. Review a short story plan before drafting. Confirm it or change the direction.
5. Read the draft and answer a focused revision question. Later, extend the same landscape as new learning needs arise.

The assistant reuses information you have already provided. It waits for choices rather than treating unanswered questions as permission to decide. If you prefer a faster start, say which choices it may make:

```text
Use $dreaming-course. Draft a five-minute story now about interdependence in ecosystems
for first-year students. Choose the landscape and animal characters for me, state your assumptions,
and keep the teaching explanation separate from the story.
```

### Choose a visual output explicitly

```text
Use $dreaming-course. Help me plan an illustrated presentation for a 20-minute
lesson on perspective in visual art. I want mostly images on the slides, with the story in speaker
notes. Ask me about the landscape, metaphor and visual style before making it.
```

Files can provide context. Images, slides and document exports depend on the tools available in your Codex environment. The assistant should explain what it can produce and agree on alternatives when needed. A storyboard or image prompts are planning material, not generated images or a finished deck. This plugin supplies teaching-design guidance and has no production helpers or runtime dependencies.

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

The package and marketplace identifiers retain their original names so existing installations can update. Version 0.4.0 adds guided dialogue, step explanations, a plan checkpoint and explicit output choices. It retains the Building Stories guidance on timeless settings, shared metaphors, animal characters and stories that grow with learning.

Maintainers can check the interaction changes using [dialogue review scenarios](tests/dialogue-scenarios.md). These are manual behaviour checks, not automated model evaluations.
