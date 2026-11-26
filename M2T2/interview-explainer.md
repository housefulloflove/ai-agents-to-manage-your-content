# The interview file, explained

## What this is

`interview.md` is a ready prompt. You put it in an empty folder, open your AI agent in that folder, and type: "read interview.md and interview me". The AI asks you questions. From your answers it builds your folder: files about you, your content, your audience and how you want AI to work with you.

This is a shortcut, not magic. Everything it does, you can do by hand. Read the file once. It is plain English and you can change it.

## Why an interview?

AI knows nothing about you. If you do not tell it, it gives generic answers. If you tell it in every chat, you get tired. So you tell it once, in a folder, and every later task reads it.

Writing from a blank page is hard. Talking is easy. So the AI asks, you talk, and it writes.

## First: how you like to talk

The very first questions are not about content. They are about you and the AI: which language (Hinglish, English or Hindi), short simple questions or a few at once, and how you want to work together (explain everything, keep it quick, cheer you on, or just ask). It starts in simple Hinglish and only gets more detailed when you show you are comfortable. It also checks itself as it goes: are your answers getting shorter, is the language right? Then it changes how it talks.

Your choices are saved, so every AI you use later talks to you the same way.

## The map

There is a lot an AI could know about you. The interview keeps it all on one map, which zooms out from you to your content:

1. Your why: why you make content, in your life.
2. Your life: what you do, your story, what you bring, your week.
3. Your mindset: your values, and whether you are trying it out or deep in it.
4. Your content: what you make, your goal, your topics.
5. Your process: every step from idea to posted, and why.
6. Your platforms: where you post, what works there.
7. Your audience: who it is for, what they need and feel.
8. Working with AI: where you need help, what feels messy.
9. Your business: whether you earn from it, and your goals.
10. Your voice and brand: how you sound, words you love and hate.

You never have to look at the map. The AI keeps it in `interviewer/map.md`, with a level for each area: not yet, light, good or deep. Read it any time to see what your folder knows.

## Breadth first, then depth

The AI does one light round over every area first. One or two questions each. That way the whole folder is useful early, even if you stop. Then it goes deeper where it matters for you, one area at a time. It always tells you which areas are still thin.

Not every area needs depth. For most first tasks, what you make, who it is for and how you sound matter most.

## Many short interviews, not one long one

You do not have to finish in one sitting. The interview stops and starts:

- **New:** the first time.
- **Continue:** if you stopped, open a new chat in the folder and type "read interview.md and continue". It says where you stopped and carries on. It never asks the same thing again.
- **Deeper:** any day later, type "interview me deeper". It picks the thinnest areas and asks about those.
- **Called by a task:** when you ask AI for a task and something is missing ("who is this ad for?"), it uses the interview to ask you only that, saves your answer, and goes back to the task.

That is why `interview.md` stays in your folder. It is the folder's way of asking you what it does not know yet.

## Checkpoints

The folder is saved as you talk. You will hear three milestones:

1. After your first three answers: "Your folder is set up."
2. Once it knows what you make, who it is for and how you sound: "Your folder is now ready for small tasks, like trying a caption in your voice."
3. After the first round: "Your folder now has a first picture of everything."

## The folder you get

```
AGENTS.md            the rules for every AI
CLAUDE.md            one line: read AGENTS.md
GEMINI.md            one line: read AGENTS.md
interview.md         the interviewer (it stays)
my-words.md          your answers, word for word
me/                  why.md, life.md, mindset.md
content/             what-i-make.md, how-i-make-it.md, platforms.md, voice-and-brand.md
audience/            who-they-are.md, landscape.md
business/            money.md
working-with-ai/     how-we-work.md
interviewer/         map.md, scratchbook.md
```

**`AGENTS.md`** is the main rules file. Any AI that works in your folder reads it first. It says: do your homework before any task (read the files you need), `my-words.md` wins if files disagree, and if something is missing, ask me using `interview.md`, then save my words. It also lists what each file holds.

**`CLAUDE.md` and `GEMINI.md`** have one line each: "Read AGENTS.md and follow it. Edit AGENTS.md, not this file. Do not add anything to this file on your own." Different tools look for different names, so all of them end up at the same rules, and you keep only one file up to date. (Codex and Antigravity read `AGENTS.md` directly.)

**`my-words.md`** keeps everything you said, exactly as you said it, with the date. It is never tidied. The other files are written by AI from it, and say so at the top. If they ever disagree, `my-words.md` wins. This is what helps AI sound like you, not like everyone.

**`interviewer/scratchbook.md`** is the interviewer's rough notes: things to ask later, links it noticed, how it thinks the interview is going. It is not written for you, but you can read it.

Empty parts of a file say "Not shared yet." Plans are marked "(plan)", so no AI mistakes a plan for a fact. Nothing is made up.

## How the AI interviews you

It starts with the small and real (your last post, your last week) before the big things (values, goals). It asks "why" after a good answer, and repeats back what it heard in your words. When you are not there yet (no audience, no clear why), it uses what you do have: a creator you love, a post you liked, what friends ask you about. "Not yet" is a real answer.

## How to answer well

- Talk like you would to a new team member on their first day. Explain things.
- Real examples beat summaries. "My best reel was about..." is gold.
- Paste a few captions or scripts you like when it asks. The AI learns your voice from them.
- "I don't know" is fine. It may ask "what would you guess?" A guess is saved as a guess.
- Skip anything private. Just say "skip".
- Answer in the language you think in. Switch any time.

## If your plan runs out

Nothing is lost. Everything is already in your folder. Wait for the limit to reset, open a new chat in the same folder, and type "read interview.md and continue".

## Which interview file do I use?

- **Paid plan, agent in a folder:** the full `interview.md`. The first round, then depth. One question at a time at the start.
- **Free plan, agent in a folder:** the short `interview.md`. The first round only, with 2 to 4 numbered questions per message to save your limit. Same folder, lighter files. Later, say "interview me deeper", or swap in the full file.
- **Just a ChatGPT chat, no folder:** the chat `interview.md`. Upload it and say "interview me". At checkpoints and at the end you get your files as `my-folder.zip`, or as text blocks to save. Keep `interview.md` in that folder, and upload both next time.

## Or build it by hand

You do not need this file at all. Make the folders and files above, write what you know, and add more over time. The interview is just faster, and reminds you of things you forgot.

## Change it

After you use it, you will see what you want different. Ask your AI: "Change interview.md so it asks about X." That is how you learn to write your own prompts.
