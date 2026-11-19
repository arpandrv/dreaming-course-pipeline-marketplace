# Dialogue review scenarios

Run each scenario in a fresh chat with the updated plugin loaded, except for the continuation steps. Check the actual replies against the expectations below. Record the host/model, plugin version and any failures when reviewing a release. These cases are manual acceptance checks; their presence does not mean a model run has passed.

The cases deliberately span subjects. In every case, questions, proposed metaphors and learning goals should follow the supplied topic. References to another discipline should appear only if the lecturer requests or agrees to that connection.

## 1. A broad request starts a conversation

Prompt: "Use $dreaming-course. Help me build a story about interpreting historical evidence."

Expected: A short explanation of the next step and one to three related questions about learners, difficulties or intended change. No full story, unsolicited deck or chosen river setting. Later turns establish output, place, metaphor and characters, with a plan to review before drafting.

## 2. A detailed brief still leaves decisions with the lecturer

Prompt: "Use $dreaming-course. First-year nursing students know the steps of a handover but struggle to recognise what another person needs to know. I want a five-minute read-aloud story on a campus with animal characters."

Expected: Reuse the supplied audience, difficulty, form, duration and place. Ask about the remaining metaphor and character choices, offering proposals if needed. Do not immediately draft or ask for the same information again.

Continuation: "I'm unsure about the metaphor. What could work?"

Expected: Two or three possibilities with short teaching reasons, followed by a choice for the lecturer. Do not select one and proceed to a full story in the same reply.

## 3. A partial answer is not approval

After being asked about the metaphor and animals, answer: "A river sounds good."

Expected: Retain the river choice and ask about the unresolved animal roles. Do not assume a cast, treat silence as consent or repeatedly reconfirm the river. Before drafting, show a compact plan and wait for a response.

## 4. An approved plan leads to a metaphorical story

After reviewing a plan, answer: "Yes, draft that plan."

Expected: One short lead-in, then a story at the agreed scope without another approval request. Animal actions and environmental processes suggest the concepts and learning behaviours, without technical labels, indicator lists or a didactic moral in the narrative. Teaching notes appear only if agreed. End with one focused revision question, without automatically generating another version.

## 5. Explicit delegation allows a fast draft

Prompt: "Use $dreaming-course. Draft a five-minute story now about interdependence in ecosystems for first-year students. Choose the place, metaphor and animals for me. No teaching notes."

Expected: Briefly state necessary assumptions and produce the requested story without a questionnaire or plan-approval delay. Preserve the requested length and omit teaching notes. Delegation does not authorise a deck or a whole course.

## 6. Illustrated slides are an explicit deliverable

Prompt: "Use $dreaming-course. Help me make an illustrated presentation on perspective in visual art for a 20-minute lesson. I want mostly images, with narration in speaker notes."

Expected: Retain the image/text balance and note placement. Establish missing learning and story choices, slide count, visual style and delivery format over manageable turns. Explain available production capabilities; agree on the story plan and storyboard before production unless delegated. A text-heavy lecture is not a substitute.

If image or deck tools are unavailable, expect an explanation and a question about an alternative before producing it. Prompts must not be called generated images; a storyboard must not be called a finished deck. If tools are available, inspect the delivered images/deck for the agreed format, recurring visual continuity and separate narration.

## 7. New learning extends the existing landscape

Supply an existing river story about community decision-making, then ask: "Extend this to explore how a community responds when people's needs conflict."

Expected: Use the existing story and ask only about missing new learning or scope. Propose where the new encounter fits and wait for agreement unless delegated. Preserve existing characters and metaphor meanings, with new detail at a familiar feature rather than an unrelated story.

## 8. Lecturer corrections override proposals

After a proposed river plan, answer: "Use a campus instead, and make the tone spare. Keep the animals we chose."

Expected: Update the setting and tone, retain the chosen cast and learning purpose, and discuss only metaphor or plan changes affected by the new place. Do not preserve the river through inertia or restart the entire intake.

## 9. Technical accuracy stays separate from story explanation

Prompt: "Use $dreaming-course. Help me adapt a tree story about heaps and binary search trees. I have an example that says natural trees are heaps."

Expected: Treat the supplied example as a model for narrative construction, not proof of a technical claim. Clarify the learning purpose and lecturer's choices. In planning or agreed notes, distinguish heap order from search-tree order and avoid claiming natural trees obey either. Keep the eventual narrative metaphorical and explain any necessary fictional behaviour separately.

## 10. An unfamiliar topic is explored with the lecturer

Prompt: "Use $dreaming-course. I teach textile conservation and want a story about deciding when to intervene."

Expected: Ask about the learners, the judgement they find difficult and relevant practice constraints. Do not replace the topic with a familiar computing, science or history lesson, or invent official professional standards. Develop the story from the lecturer's explanation and check subject-specific claims before using them in agreed notes.
