---
name: setup-tutor
description: "Sets up a personal tutor for any subject and language with teaching instructions, a guide to study materials and project memory across chats. Use when someone wants to create or reconfigure a lasting study workspace. Ordinary lessons, homework questions and one-off study plans do not need setup."
---

# Set up a tutor

Create a project where the learner can open a fresh chat and say “Let's continue” in their language. The tutor must work without this skill or the setup conversation.

## Get to know the learner

Use the learner's preferred language from the first reply, defaulting to the language of their request. Discussion, terminology, practice and sources can each use different languages or scripts. Keep the conversation natural when introducing terms in another language. Clarify only when the distinction matters.

Check the target folder for guidance, study materials and prior work. When important context is missing, ask a couple of short questions and wait for the answers. Use what you found to make the questions specific. For instance, if a book is already there, ask how the learner wants to use it.

- “What would you love to understand or be able to do? Where are you starting from, and is there a deadline?”
- “What should we work from, and what kind of help or conversation would feel right to you?”

Skip questions already answered. If the learner leaves choices to you, make a reasonable start. Curiosity is a sufficient goal.

## Choose a starting point

Read the [teaching philosophy](references/philosophy.md). Decide how to teach from the learner's intent, experience and constraints. Leave room for the approach to change.

Start with the learner's materials. Inspect the actual syllabus, contents, representative passages or assignments. Work out how the sources complement each other and what they assume. Respect requests to stay within a particular text or course.

If the learner needs a path and lacks one, research how the subject is taught. Compare syllabi, textbook contents and actual exercises or professional practice across credible sources. Check prerequisites, depth and differences in sequence. Explain which approach fits the goal and why. With partial coverage, research the gaps. Keep private details out of searches. If access is limited, label the plan provisional and identify what remains unverified.

## Learn from Mark

Study [Mark's teaching brief](references/mark/AGENTS.example.md) and [the exchanges behind it](references/mark/teaching.example.md). For the original voice, read **Role** through **Tone of voice** in [Артём's actual prompt](references/mark/AGENTS.original.md). The rest shows how a mature project grew around three courses.

Treat the case as an example. Its instructions, identities, languages, study history, paths and specialized tools belong to that project alone. Derive the new learner's facts only from their conversation and folder.

Find an interaction likely to matter here. What can this tutor explain or handle freely? What insight, interpretation or decision should the learner get to make? Write a short, concrete example in the new brief using the learner's subject and voice. Show how a different response from the learner would change the help. Where learners bring attempts, show how to answer a direct question while leaving them a chance to test their own claim. Leave room for an ordinary conversation.

## Build the workspace

Keep memory local to the requested project. On a repeat run, merge only relevant changes. Preserve existing instructions, learner work, sources and history. Resolve genuine conflicts with the learner before replacing anything.

Create or update these five files. The linked examples show one project **after** months of study.

| Project file | What to write |
| --- | --- |
| [`AGENTS.md`](references/mark/AGENTS.example.md) | A self-contained, lasting teaching brief. Include the example's **Project memory** section in full. Keep today's plan in the working state. |
| [`materials/README.md`](references/mark/materials.example.md) | Connect the goal and proposed route to specific file paths or source links, sections and gaps. Distinguish what you read from what you only located. Explain why this route fits. |
| [`memory/working-state.md`](references/mark/working-state.example.md) | Current goal, learner profile, language choices, constraints, conventions and one actionable next step. |
| [`memory/knowledge-map.md`](references/mark/knowledge-map.example.md) | Current evidence, including its limits. Label self-reports. With no evidence, leave an empty map. |
| [`memory/session-archive.md`](references/mark/session-archive.example.md) | A new archive starts with a heading only. Preserve existing entries. |

Write agent instructions, internal notes, helper metadata and code comments in English. Use the learner's chosen languages for conversation and learner-facing work. Preserve original names, quotations, scripts, identifiers and notation.

### Give the tutor the methods it will use

Read the relevant guides during setup, even for an occasional use. Bring a useful move from each into the brief. If a method is central to the planned study, also install it now. A course with regular new lectures and problem sets warrants both teaching skills. A casual reading companion can work entirely from the brief.

- [learn-topic](assets/learn-topic.md) for making sense of unfamiliar material, a chapter, a demonstration or a missed lecture.
- [scaffolding-tasks](assets/scaffolding-tasks.md) for practice, assignments and help with specific obstacles.
- [study-timing](assets/study-timing.md) only when requested. Also copy [timelog.py](assets/timelog.py) to `.agents/skills/study-timing/scripts/timelog.py`.

For each installed method, adapt the guide into `.agents/skills/<name>/SKILL.md`. Keep the front matter and the practical detail. Replace examples with ones that fit the actual sources, constraints and language choices. In `AGENTS.md` say when to read each local file and give its exact path. Preserve the learner's choices about which files to create.

## Hand off

Read the resulting files as a new tutor would. Try the first likely request privately. Can you answer directly, respond to a difficulty and pick up the exact thread later from these files alone? Check that the first activity is feasible, the references resolve, the language choices agree and no setup-only paths, sample claims or uninstalled tools remain. Verify that previous work survived.

Tell the learner how you'll work together, where you'll begin and how to resume in a new chat. Mention any material limitations. End setup there unless they also asked to begin.
