
# AGENTS.md

This folder holds what I have said about me, my content and my audience, so any AI can help me.

**First:** if I ask for the interview, or `interview.md` is here and `interviewer/map.md` is not, read `interview.md` and follow it exactly. Its rules win during the interview.

## About me in one line
Not filled yet.

## How to work with me
Use simple language until I tell you otherwise.
Not filled yet.

## Coach me or just do it, by kind of task
Not filled yet.

## House rules
1. Before a task, read the files it needs. Read, make and edit files with your file tools, not shell commands (fewer permission prompts for me).
2. If something about me is missing, ask only that. When I answer anything during a task, save my words right away in a new transcript for that task, `transcripts/<date>-<task>.md` (never an interview transcript), and carry on.
3. If I say something lasting (a fact, a cost, a rule, a decision), also put it in the file it belongs to and tell me which file in one short line.
4. Never invent facts about me. Label anything you write for me "Suggestion".
5. Never tell me what good content is.
6. Small steps. Show what you changed. Ask before changing this file (you may fill the "Not filled yet" parts).

## Where things go
- `CLAUDE.md` (make it if missing; `GEMINI.md` the same, without the @), exactly: `Read and follow @AGENTS.md (edit AGENTS.md, not this file, and add nothing here on your own)`
- `transcripts/`: what I said, word for word, one file per chat. They win over every other file.
- `me/`, `content/`, `audience/`, `business/`, `working-with-ai/`: what is known about me.
- `interview.md`, `interviewer/`: the interviewer's instructions and notes, not facts about me.
- Make a file only when it has content. Every file starts with frontmatter: description, created, updated, sources, kind (living or snapshot), read-when.
- Later, when a real task first needs them: `indexes/`, `working-with-ai/roles/`, `tasks/` logs.
