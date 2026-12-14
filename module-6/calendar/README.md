# Your content folder

This file explains how your content folder is laid out and how `calendar.html` reads it. It is written for you and for your AI. When you ask your AI to add, change or move anything in this folder, tell it to read this file first.

## Setting it up: two prompts

Put `calendar.html` and this `README.md` in your main content folder (the one you use with your AI). Then give your AI one of these. (The same prompts are at the top of `calendar.html`.)

**Prompt A: make the calendar fit my folder**

> Read README.md in my content folder. Then open calendar.html and read the CHANGE ME part at the top. Look at my folder and change only CONFIG so the calendar reads my folder: my folder names (including my four stage folders), the words I use in my task-details.md files, my platforms, my statuses, and my brand name and colour. Do not change anything else in calendar.html. Reply 'done' and list what you changed.

**Prompt B: put my content folder into this layout (safe: backup first, plan first)**

> Read README.md in my content folder. It explains a layout: content-production has four stage folders (idea, in-progress, ready-to-publish, published). Each content piece is ONE folder inside the stage it is in, with its task-details.md, writing and design folders (and optional package, thumbnail, assets). non-content holds tasks that are not content. STEP 1: make a full backup copy of my whole folder, next to it, with today's date in its name, and tell me where it is. STEP 2: look at my whole folder (scripts, graphics, tasks, ideas) and show me a plan: which piece folder each file goes in, and which stage each piece is in. Move nothing yet. STEP 3: only after I say yes, rearrange the files, write one task-details.md per piece (date, platforms, tasks), make each idea a piece folder in the idea stage, and write index.md as a short status summary. Never delete anything. Leave the backup alone. At the end, tell me what moved.

## Changing the calendar to fit your folder

All the calendar's settings are in one place: the **CHANGE ME** part at the very top of `calendar.html`. It has a short guide for your AI. Your AI should change only that part. Three small asks you can type:

1. "Read README.md. My pieces are in a folder called `videos`, not `content-production`. Change the CHANGE ME part of calendar.html to match. Change nothing else."
2. "Read README.md. My channel is called Padhai Wala Rohit and my brand colour is #ff6600. Put that in the CHANGE ME part of calendar.html. Change nothing else."
3. "Read README.md. In my task-details.md files I write `date:` instead of `publish:` and `stage:` instead of `status:`. Change the CHANGE ME part of calendar.html to match. Change nothing else."

After any change: save `calendar.html`, open it again in the browser, and choose your content folder.

## How the folder is laid out

```
my-content-folder/
  README.md                  <- this file
  calendar.html              <- double-click to open your calendar
  index.md                   <- short status summary, kept by your AI
  content-production/        <- all your content, in four stages
    idea/                    <- ideas that are not started
      probability-one-shot/  <- one folder per content piece
    in-progress/             <- being written, shot or edited
      heights-and-distances/
        task-details.md      <- the piece's date, platforms, tasks
        writing/             <- script, captions
        design/              <- thumbnail work, graphics
        package/             <- (optional) title.md, description.md, tags.md for publishing
        thumbnail/           <- (optional) the final thumbnail
        assets/              <- (optional) footage, music, anything else
    ready-to-publish/        <- finished, waiting for its day
      ch3-word-problems/
    published/               <- already out
      word-to-equation-short/
  non-content/
    tasks.md                 <- tasks that are not content: tuition, emails, things to buy
```

Rules:

- A piece is one folder, and it sits inside one stage folder. Everything for the piece (writing, design, package, task details) is in that folder, not in a separate graphics or scripts folder.
- **The stage folder is the status.** To move a piece from `idea` to `in-progress`, move its whole folder. The calendar shows the stage name as the piece's status. A `status:` line in `task-details.md` is ignored for a piece inside a stage folder.
- Name a piece folder in small letters with dashes, no spaces: `heights-and-distances`.
- **Never rename a piece's folder** to change its date. The date lives only inside `task-details.md`.
- The calendar never moves folders. Dragging a card changes only the `publish:` line.
- Old layout still works: a piece folder placed directly inside `content-production` (no stage folder) is read too, and its `status:` line is used.
- `planned-ideas.md` is optional and old-style. If you still have one, its lines are read and shown faded. New ideas should be folders in `idea`.
- `non-content` holds every task that is not a content piece. Its files use the same task lines as below.
- `index.md` is a summary your AI writes. The calendar does not read it.

## What goes in task-details.md

It starts with a few top lines between two `---` lines. Each top line is a word, a colon, and a value. Then a short note, then the tasks.

```
---
title: Heights and distances: poora chapter
publish: 2026-12-19 18:00
platforms: YouTube, WhatsApp channel
status: scripting
owner: Rohit
---

# Heights and distances: poora chapter

Examples are ready. Gaurav needs 2 days to edit.

## Tasks

- [ ] Script | Rohit | 2026-12-14
- [ ] Edit | Gaurav | 2026-12-17
- [x] Record | Rohit | 2026-12-15
- [ ] Notes PDF on the WhatsApp channel | Rohit | after publish
```

The top lines:

| Line | What to write |
|---|---|
| `title:` | The name of the piece. |
| `publish:` | The date and time it goes out, like `2026-12-19 18:00` (year-month-day, 24-hour time). Leave it empty (`publish:`) if there is no date yet. Always keep this line. |
| `platforms:` | Where it goes, separated by commas. Use these names: `YouTube`, `YouTube Shorts`, `Instagram`, `LinkedIn`, `WhatsApp channel`. The first one sets the card's colour. |
| `status:` | Only used for a loose piece (no stage folder). Inside a stage folder, the folder name is the status and this line is ignored. |
| `owner:` | Optional. Who is in charge of the piece. |

The tasks, one per line:

```
- [ ] what to do | who does it | due date
```

- `[ ]` means not done. `[x]` means done.
- The due date is `2026-12-17`. If there is no date, write `no date`. For things done after the piece goes out, write `after publish`.

## The package folder (optional)

When you finish the packaging step, put the results in the piece's `package` folder: `title.md` (the title), `description.md` and `tags.md`. Any `.md` or `.txt` file there counts. If the folder exists, click the card and the first line of each file shows in its pop-up.

## planned-ideas.md (optional, old style)

Older folders may have `planned-ideas.md`: one line per idea that has no folder yet. The calendar still reads it, shows it faded, and dragging changes only that line's date. You do not need it: put ideas in the `idea` folder instead.

```
- 2026-12-29 | WhatsApp channel | Pre-board formula PDF | ideas/pre-board-revision/formula-pdf-for-whatsapp-channel.md
- no date | YouTube | Statistics board questions | ideas/board-questions/statistics-board-questions-february.md
```

## How to add a new piece

1. Make a new folder inside `content-production/idea` (or the stage it is in), like `probability-one-shot`.
2. Inside it, make `task-details.md` with the top lines and tasks above. Make the folders `writing` and `design`.
3. Click **Reload** on the calendar, and ask your AI to update `index.md`.

## How calendar.html reads this folder

- When you open it, it asks you to **Pick your main content folder** (the one you use with your AI, where this file is). A web page can't open a folder by typing its path, so it opens the "choose folder" window instead. Chrome or Edge will ask if the page may see and change it. Say yes.
- It works whichever folder you pick: your main folder, a folder one level above it, the `content-production` folder itself, or one piece's folder. If you pick `content-production` or one piece, it shows only the pieces; pick the main folder to also see planned ideas and non-content tasks. If it finds nothing, it says what it looked for.
- Next time, Chrome or Edge remembers the folder. It opens it straight away, or shows **Open "your folder" again**.
- It reads every `task-details.md` inside the four stage folders of `content-production` (and loose pieces from the old layout), every line of `planned-ideas.md` if there is one, and the task lines in the `non-content` files. A piece in `published` is never at risk.
- **Week** and **Month** show everything on its date:
  - content pieces: the title (long titles are cut short on the card), the time and platforms, and a status tag. The edge colour is the first platform.
  - planned ideas, faded, with a dashed edge
  - non-content tasks that are not done, small and grey, on their due date
- Things with no date show under **No date yet**.
- **Platform buttons** at the top switch a platform off and on. A piece shows if any of its platforms is on.
- **Click a card** to open its pop-up: the full title, date and time, platforms, status, owner, every task with who and when (done ones ticked), the package files, and the piece's folder. Esc, the ×, or a click outside closes it. Hover over a card for a short preview.
- In a small window (under about 1000 px wide), **Week** shows one row per day, and **Month** keeps its 7 columns and scrolls sideways. Month then shows platforms as coloured dots only; their names are in the pop-up.
- It opens on this week (the week of `today`). If this week has nothing in it, it jumps to the next date that has something.
- A piece is marked **at risk** (a red card with an "At risk" tag) when a task that is not done:
  - is past its due date, or
  - is due on the publish date or after it.
  Pieces in `published` (or with status `posted`) are never at risk. Tasks with `no date` or `after publish` are not checked. Click the card to see why.
- **Drag a piece or a planned idea to another day** to change its date. For a piece, only the `publish:` line in its `task-details.md` changes, and the time stays. For a planned idea, only its line in `planned-ideas.md` changes. Nothing else in the files changes.
- **Reload** reads the folder again. Click it after your AI changes any file.
- In Firefox or Safari the calendar can show your folder but cannot move anything. Use Chrome or Edge on a laptop or computer to move things.

## If you change the layout, change CONFIG

If you rename a folder or a file, rename a top line, add a platform or add a status, also change the CHANGE ME part at the top of `calendar.html`. Each setting there has a short note saying what it does:

- `contentFolder`: the folder that holds the stage folders (now `content-production`)
- `stageFolders`: the four stage folders, in order (now `idea`, `in-progress`, `ready-to-publish`, `published`)
- `packageFolder`: the optional folder inside a piece for title, description, tags (now `package`)
- `today`: leave `""` for the real date. For a demo, write a date like `"2026-12-12"` so every recording shows the same days
- `detailsFile`: the details file in each piece folder (now `task-details.md`)
- `nonContentFolder`: the folder with other tasks (now `non-content`)
- `plannedFile`: the optional old-style ideas file (now `planned-ideas.md`)
- `fields`: the words your top lines use (`title`, `publish`, `time` if your time is on its own line, `platforms`, `status`, `owner`)
- `brand`: your brand name, colour, and an optional logo (a path like `brand/logo.png`, from where `calendar.html` is)
- `statuses`: the list of statuses
- `doneStatuses`: statuses that are never at risk (now `published`, `posted`). A piece in the last stage folder is never at risk, whatever that folder is called.
- `platformColours`: each platform's name and colour
- `atRiskDaysBefore`: a task due less than this many days before publish makes the piece at risk (now 1)
- `defaultTime`: the time given to a piece that gets a date for the first time (now 18:00)
- `weekStartsOn`: 1 for Monday, 0 for Sunday

## Adding a view

`calendar.html` has Week and Month. To add another (a timeline, a list), ask your AI: "Read README.md and the VIEWS comment in calendar.html. Add a timeline view the same way the others are built, without changing how anything else works." All views are registered in one place (`VIEWS`): one new entry plus one draw function. Reading the folder and saving dates stay as they are.
