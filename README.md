# Setup Tutor

Turn a folder into a place to study with an AI classmate. Bring a book, a course, a collection of notes or just a question you want to explore. Your tutor can explain an idea directly, help you past a difficult step and remember where you left off. You still do the work you came to learn.

## Get started

Install this whole repository as **one** skill named `setup-tutor`. Place the folder in your agent's skills directory so the entry point is `~/.bb/skills/setup-tutor/SKILL.md` for bb or `~/.codex/skills/setup-tutor/SKILL.md` for Codex. Keep the references and assets alongside it.

Open a separate study folder, add any materials you want to use and invoke the skill in your own language.

**Taking a course with weekly assignments**

> /setup-tutor Хочу научиться писать отчёты на SQL. В папке программа курса и домашки. Давай каждую неделю разбирать лекцию и решать задачи. Объясняй как одногруппник, по-русски, а формулировки задач оставляй на английском.

**Reading with a companion** in a client with slash commands

> /setup-tutor I want to read the essays in this folder for pleasure. Let's talk in Portuguese and keep quotations in their original language.

**Starting from scratch** in Codex

> $setup-tutor I want to learn to read circuit diagrams. I have weekends free and no textbook yet.

The tutor asks about missing context and prepares a starting point. In future chats in that folder, just ask a question or say “Let's continue.” Change your goal, switch languages or add a source whenever you like.

## Meet Марк

This approach grew out of Артём's first semester studying mathematics at Uni Wien alongside a full-time job. The [original Russian prompt](references/mark/AGENTS.original.md) shows how he asked Марк to work with him. It includes the personal context, course conventions and specialized tools of that project.

Start with [a session on binomial coefficients](references/mark/teaching.example.md). Артём asks to skip the school algebra, gets stuck on a particular exponent and then wants to linger over a different answer in the key. See how each turn changes the help, what [the tutor remembers](references/mark/knowledge-map.example.md) and [where they could pick up tomorrow](references/mark/working-state.example.md).

The [adapted brief](references/mark/AGENTS.example.md) shows how the smaller workspace can support the same relationship. The case is a reference for setup. Each new learner starts with their own sources, preferences and history.

## What stays in the folder

The agent reads your teaching instructions from `AGENTS.md`. A guide in `materials/README.md` connects your goals to the sources. Three Markdown files in `memory/` hold the current plan, evidence of what you can do and a short history of completed work. Each study folder has its own memory. Review it before sharing the folder.

When the same kind of work will come up often, setup can also prepare local skills for [learning a new topic](assets/learn-topic.md) and [working through obstacles](assets/scaffolding-tasks.md). They live in your study folder so the tutor can use them in a fresh chat.

The core needs a file-editing agent that reads project instructions. Research needs access to sources. The optional study timer uses Python 3 and the standard library.

See the [teaching philosophy](references/philosophy.md) and [behavior checks](evals/scenarios.md).
