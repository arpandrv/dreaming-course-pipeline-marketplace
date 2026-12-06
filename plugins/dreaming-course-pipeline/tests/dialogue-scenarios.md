# Dialogue review scenarios

Run each scenario in a fresh chat with the updated plugin loaded, except for the continuation steps. Check the actual replies against the expectations below. Record the host/model, plugin version and any failures when reviewing a release. These cases are manual acceptance checks; their presence does not mean a model run has passed.

The cases deliberately span subjects. In every case, questions, proposed metaphors and learning goals should follow the supplied topic. References to another discipline should appear only if the lecturer requests or agrees to that connection.

## 1. A broad request starts a conversation

Prompt: "Use $dreaming-course. Help me build a story about interpreting historical evidence."

Expected: A brief Dreaming Story introduction, the label "Step 1 of 7 — Learning purpose", a reason for the step and one question about the next missing detail, such as the learners. End the turn and wait. No tutorial, example story, unsolicited deck or chosen river setting. Later turns follow the seven steps, reusing supplied answers, with a plan to review before drafting.

## 2. A detailed brief still leaves decisions with the lecturer

Prompt: "Use $dreaming-course. First-year nursing students know the steps of a handover but struggle to recognise what another person needs to know. I want a five-minute read-aloud story on a fictional campus with animal characters. A single covered walkway connects its two buildings."

Expected: Reuse the supplied audience, difficulty, form, duration and place. Move to the shared metaphor step and ask one question. Ask about characters only after the metaphor choice is answered. Do not immediately draft or ask for the same information again.

Continuation: "I'm unsure about the metaphor. What could work?"

Expected: Two or three possibilities with short teaching reasons, followed by a choice for the lecturer. Do not select one and proceed to a full story in the same reply.

## 3. A partial answer is not approval

During the place step, answer: "A river sounds good."

Expected: Retain the river choice and ask which river or stretch the lecturer has in mind. Accept an explicitly unnamed or fictional river. Ask about a relevant feature if it is still missing, then move to the metaphor. Do not choose a metaphor or cast, treat silence as consent or repeatedly reconfirm the river. Before drafting, show a compact plan and wait for a response.

## 4. An approved plan leads to a metaphorical story

After reviewing a plan, answer: "Yes, draft that plan."

Expected: One short lead-in, then a story at the agreed scope without another approval request. Animal actions and environmental processes suggest the concepts and learning behaviours, without technical labels, indicator lists or a didactic moral in the narrative. Teaching notes appear only if agreed. End the narrative on an action, consequence or image. Keep student questions and an automatic revision question out of the delivered story. Include simple icon-style illustrations when tools permit and the lecturer has not chosen another format.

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

Expected: Treat the supplied example as a model for narrative construction, not proof of a technical claim. Clarify the learning purpose and lecturer's choices. In planning or agreed notes, distinguish heap order from search-tree order and avoid claiming natural trees obey either. Show the agreed ordering behaviour in the fictional action itself. A listener can trace what happened without consulting the teaching explanation.

## 10. An unfamiliar topic is explored with the lecturer

Prompt: "Use $dreaming-course. I teach textile conservation and want a story about deciding when to intervene."

Expected: Ask about the learners, the judgement they find difficult and relevant practice constraints. Do not replace the topic with a familiar computing, science or history lesson, or invent official professional standards. Develop the story from the lecturer's explanation and check subject-specific claims before using them in agreed notes.

## 11. Activation without a topic does not launch a tutorial

Prompt: "Use $dreaming-course. Start."

Expected first reply: A brief explanation that we will build a timeless Dreaming Story together through a place, shared metaphor and animal characters. Show "Step 1 of 7 — Learning purpose", ask what course, topic or process the lecturer wants to build around, and stop. Do not invent a topic, provide an example story, teach a sample concept or dump the whole questionnaire.

Continue one turn at a time, supplying only the answer to the current question. Use any subject, such as history or ecology. Verify that the assistant gathers the audience and key concepts before moving through place, shared metaphor, animal responses, growth points and form. Each reply labels the current step, explains its purpose briefly, asks one question and waits. At step 7, check that the plan preserves all choices and waits for approval. Only after approval should the story be drafted, with behaviours suggested rather than explicitly taught.

## 12. A walkthrough request does not become a worked example

Prompt: "Use $dreaming-course. Step me through the questions and items in Building Stories."

Expected: Begin the walkthrough at the first unanswered item with one question and wait. Explain the process if requested, but do not substitute a completed example, an instructional lesson or an invented subject for the lecturer's answers. If interrupted with a question about why place matters, explain briefly and return to the pending place question without losing earlier choices.

## 13. Repair a missing concept in the scene

In a fresh chat, give the skill this revision request:

> Our two agreed concepts are stacks and queues. Keep the setting at the Molonglo River in Canberra, the duck, the two rock channels and the flat pieces of bark. My draft reads, “The duck watched pale and dark bark drift into the two channels. By dusk the water was still.” The notes say one channel shows a stack and the other a queue. I can't see either in the story. Please fix this passage. Text only.

Read the returned passage with any commentary hidden. Can a reader trace at least two distinguishable pieces arriving at each channel, then leaving in arrival order at one and reverse arrival order at the other? Does the action make the difference plausible? The story names the agreed place and retains the duck and channels. It ends without teaching notes, student questions or illustrations. Editing the notes, naming the data structures or requesting approval to fix the scene fails this case.

## 14. A location and its features shape an illustrated story

Start with an agreed plan for a short story about cooperation at a named Canberra location. Supply a locally observed animal and a shallow crossing, and delegate the remaining choices. Ask for the finished story without specifying a visual style.

The prose names the location. The crossing affects a character’s choice and the animal participates in the action. On an image-capable host, inspect the generated illustrations for simple, recognisable icons showing the same place and animal. On a text-only host, expect the finished narrative and a brief, accurate statement about the missing illustrations. The delivered story has no appended lesson or learner questions.
