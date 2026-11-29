# The interview file, explained

## What this is

You download two files and put both in an empty folder:

- **`interview.md`**: the interviewer. It asks you questions and writes down your answers.
- **`AGENTS.md`**: the house rules for your folder. Every AI that works there reads it first.

Open your AI agent in that folder and type: "read interview.md and start". That one line is all you ever type. Next time, same line: it carries on where you stopped.

This is a shortcut, not magic. Both files are plain English. Read them, and change them.

## Why an interview?

AI knows nothing about you, so it gives generic answers. You tell it once, in a folder, and every later task reads it. Talking is easier than writing from a blank page.

## How it goes

- A short welcome, then one question: how you like to work. It asks one question at a time unless you want more.
- Then a bit about you (your name, what you do, where you're based), and open questions: your topic, your audience, why you make this, how you sound. Not started yet? That is fine: it asks about your plans and ideas.
- It talks in simple English. Want another language or style? Just say so.
- It goes wide first: a light round over ten areas (your why, life, mindset, content, process, platforms, voice, audience, working with AI, business). Deeper parts wait for later interviews.
- Once it knows what you make, who it is for, and how you sound, it says: "We now have enough to start working." You can try a small task then, or keep going.
- When you stop, it tells you what your folder learned and what to try next.

## The folder you get

```
AGENTS.md, interview.md   the two downloads
CLAUDE.md, GEMINI.md      one line each, pointing to AGENTS.md
transcripts/              what you said, word for word, one file per chat
me/                       why.md, life.md, mindset.md
content/                  what-i-make.md, how-i-make-it.md, platforms.md, voice-and-brand.md
audience/                 who-they-are.md
business/                 money.md
working-with-ai/          how-we-work.md
interviewer/              map.md: what the folder knows so far, area by area
```

The transcripts are the record. The other files are written from them, and if they disagree, the transcript wins. Nothing is made up: a file appears only once you have said something for it. More folders (guides, roles, task logs) get added later, when real tasks need them.

`CLAUDE.md` says "@AGENTS.md", so Claude reads the rules straight away. Codex reads `AGENTS.md` by itself.

## How to answer well

- Talk like you would to a new team member. Explain things.
- Real examples beat summaries. Paste a caption you like when it asks.
- "I don't know" is fine. So is "skip".

## If your plan runs out

Nothing is lost: it is all in your folder. Wait for the reset, open a new chat in the same folder, and type the same line. (Chat version: upload `interview.md` and your zip to a new chat, and type the same line.)

Effort level: most tools let you pick how hard the AI thinks before it replies (for example Low, Medium, High). Higher effort uses more of your plan for each reply. For the interview, a low or light setting is enough: it only asks questions and writes down your answers.

## Which interview file do I use?

The paid and free ones use the same `AGENTS.md` (the second download). The chat one carries its own copy inside the file.

- **Paid plan, agent in a folder:** the full `interview.md`.
- **Free plan, agent in a folder:** the short one: five messages of a few numbered questions each, to save your limit.
- **A plain ChatGPT chat, no folder:** the chat one. Upload only `interview.md`. You get your folder as a zip; if the chat cannot make files, you get a short "About me" text to paste into new chats.

## Change it

After you use it, ask your AI: "Change interview.md so it asks about X." That is how you learn to write your own prompts.
