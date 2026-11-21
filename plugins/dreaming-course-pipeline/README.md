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

The plugin walks through the Building Stories items one question at a time, showing the current step and waiting for your answer:

1. Learning purpose: the topic, learners and key concepts.
2. Place: the landscape where the timeless story unfolds.
3. Shared metaphor: one consistent theme connecting the concepts.
4. Animals and responses: characters whose actions suggest learning behaviours.
5. A story that grows: familiar features where later learning can be added.
6. Form and scope: a read-aloud story, separate teaching notes, lecture or illustrated presentation.
7. Review the plan, then draft once you agree.

It starts with story development rather than a tutorial or an example lesson. Each step can take several turns, and questions already answered in your brief are skipped. After drafting, it asks a focused revision question.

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

The package and marketplace identifiers retain their original names so existing installations can update. Version 0.4.1 makes the Building Stories walkthrough explicit: seven labelled steps, one question per turn, and no tutorial or example-story opening. It retains support for any subject, lecturer choices, timeless settings, shared metaphors, animal characters and stories that grow with learning.

Maintainers can check the interaction changes using [dialogue review scenarios](tests/dialogue-scenarios.md). These are manual behaviour checks, not automated model evaluations.
