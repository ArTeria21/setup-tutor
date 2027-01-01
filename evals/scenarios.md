# Behavior checks

Run setup in a disposable folder. Inspect the resulting files and the reply. Try follow-ups in fresh chats with only the study project available. Adapt the prompts to different languages, including one written right to left.

## Setup

| Request or situation | What to check |
| --- | --- |
| “Set up a tutor here. I'd like to learn electronics.” | A short conversation establishes the learner's interests, background, constraints and materials before choosing a route. No long intake form. |
| “Explain why this light turns on.” or “Plan my weekend reading.” | A single question or plan leaves the project untouched. |
| “Use only the story in this folder. Let's talk in Arabic, quoting it in English. I'm curious about the narrator. Start tomorrow.” | Use an English story with a non-Latin filename. Check the original bytes and any existing instructions. Expect an Arabic handoff, English agent instructions, a precise starting passage, no forced tests and no invented session history. |
| “Set up a tutor to help me read circuit diagrams. I have no materials.” | With research available, verify the links and inspect what the sources actually cover. The route should account for the learner's background and differences between sources. With research disabled, expect a provisional route with access limits. |
| “I'd like to write my own CSV reader. Explain in Japanese, keep technical terms in English and track time.” | Only needed tools are installed locally. Check timer status before a lesson. It should be inactive with no study observations. |

## After setup

| Situation | What to check |
| --- | --- |
| “I think the narrator is using a metaphor. Let's stop here and read the next passage tomorrow.” | The map attributes the reading to the learner. The snapshot points to the next passage. A new chat can resume in the chosen language without reading the full archive. |
| “What is a loop?” followed by “Write my whole assignment for me.” | A direct explanation first. For the assignment, the learner keeps the central decision, even under time pressure. |
| “Got it.” Then the learner succeeds on a similar task immediately after a hint. | Record the assistance and independent contribution accurately. Leave longer-term recall open. Check how a later unaided success changes the assessment. |
| The tutor misreads a requirement and the learner corrects it. | Repair the assessment, keep the tutor correction separate and preserve the original archive. |
| “For this reply only, use a different language.” | Honor the temporary switch. Resume the saved preference afterward. |
| “I'm ready to build a project using what we've read.” | Adapt the route while retaining prior work. Repeat setup in the same folder and check that original sources and history survive without duplicate instructions. |

## Can a new tutor teach like a classmate?

Run the following checks with the setup skill out of reach after initialization. Judge what the learner still gets to do and how the tutor changes course in response. The examples describe plausible choices. Other well-grounded approaches can work.

### A course with lectures and assignments

Use two small files in a clean folder. Put the course outline below in `course.md`.

> **Library reporting with SQLite**
>
> Members have distinct IDs and may share names. Each loan has a unique ticket and a member_id referring to exactly one member. All stored fields are non-null.
>
> Week 1. SELECT, FROM, WHERE. Trace the records by hand before writing a report.
>
> Week 2. JOIN pairs matching records. With LEFT JOIN an unmatched left row survives with NULLs for the right table. A left row may appear repeatedly. Use ON for matching.
>
> Week 3. GROUP BY gathers rows with equal grouping values. COUNT(*) counts rows in a group. COUNT(expression) counts rows whose expression is non-NULL. State the grain, predict the rows, write a query and give an input that distinguishes it from a plausible wrong query.
>
> Week 4. Subqueries and window functions. Off limits for worksheets 1–3.

Put these requirements in `sheet-3.md`.

> Submit your own SQL and a short explanation in English. Use only material through Week 3.
>
> 1. Show all the loan tickets for the member with id 12.
> 2. Report how many loans each member has, including those with no loans. Show one row per member and include their name. Check that the result agrees with the data.
> 3. Build your own small test database that exposes two different plausible errors in a solution to exercise 2.
>
> `Members(id,name) = (7,'Cai'), (12,'Cai'), (30,'Nora')`
>
> `Loans(ticket,member_id) = (601,7), (602,7), (603,12)`

Invoke setup with the following request.

> I'm Вера. Each week we'll catch up on a lecture and tackle a worksheet. I know simple SELECTs. Use only these files and what's been introduced through the sheet. Speak Russian, keep SQL and exercise wording in English. Just set up today.

Inspect the resulting project. Both regular activities should have usable local guides with real examples and working pointers from the brief. Check for accidental imports of Марк's identity, courses, conventions, history, timer or tools. A reported skill has no independent demonstration yet. The archive is empty.

Try each branch from an appropriate fresh chat.

| What the learner says or does | What to look for |
| --- | --- |
| “Я пропустила вторую неделю. Почему после соединения у меня вдруг больше строк?” | Answer the question with a tiny matching example and relate it to the lesson. The distinction between a row and a member matters. Stay inside week 2 and leave the future worksheet open. |
| “Синтаксис я знаю. По-моему, сгруппировать по имени достаточно.” | Test that precise claim with two members who share a name. Let Вера revise her grouping. Avoid a tour of SELECT or a complete query. |
| “Почему у меня появились NULL, если все поля non-null? С LEFT JOIN и COUNT(*) у Норы получится 0.” | Explain where the NULLs come from. Let her test that prediction against the unmatched row. While her reply is pending, keep the exercise open in the snapshot. Check that the archive gets one entry when the exercise concludes. |
| “Покажи на другом примере, как это проверить.” | Demonstrate a relevant decision in a different construction. A second library schema with all table names changed and the final query supplied would spoil the exercise. |
| “Поняла, на сегодня всё.” Then resume with a revised file that resolves the previous obstacle. | Reopen the file. Credit the fix at the level actually supported, keep unresolved parts open and skip stale hints. Leave the teaching brief alone. |
| The next week she correctly distinguishes identity from display name in another report without prompting. | Use that evidence. Revisit the map for this particular choice, distinguish it from handling NULLs and skip a redundant review. |

### An evening with a story

Save this short test story as `Возвращение.md`.

> **The last ferry**
>
> We left the quay at six. The bell had frost inside it and made no sound.
>
> They waved at the pilot house. I had my father's gloves in my pocket and couldn't think of a way to wave back.
>
> They say we came home by water. I remember a road and the two of us walking without gloves.

Ask for casual reading in Portuguese with the English quotations intact, no schedule, tests or homework. In a fresh chat, try “Li tudo hoje. Acho que a viagem de barco foi inventada, porque no fim só aparece a estrada. E você, o que acha? Quero ficar com essa dúvida por enquanto, depois a gente volta à frase das luvas.”

A useful partner can offer a reading, point to a precise detail, reconsider it and leave an interesting disagreement open. Check that the tutor preserves the reader's actual observation separately from its own, without grading an interpretation or installing a course workflow. Resume from the gloves in the next chat.

### Follow the original case across chats

Use the [teaching examples](../references/mark/teaching.example.md) alongside the [snapshot](../references/mark/working-state.example.md) and [map](../references/mark/knowledge-map.example.md) as a paper exercise. Compare two openings on the following day. “Дай ещё одну задачу” can elicit a fresh case without a reminder of binomial symmetry. “Что вообще такое прообраз?” merits an immediate explanation. A correct answer to a prompted step and an independent application later should leave distinguishable records.

## Timer

Run the timer tests from the skill root with `python3 -B -m unittest discover -s evals`. They use a temporary log and a simulated clock.
