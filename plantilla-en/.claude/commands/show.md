---
description: Show on an HTML page how the work is going, a mockup with variants or an explanation, using the language in DESIGN.md
argument-hint: "[progress | mockup <what> | explain <page or topic>]"
---

# SHOW: $ARGUMENTS

Makes a page to look at, instead of a long text in the chat. It is not a wiki operation: it creates no pages in `wiki/` and is not logged.
Quadrant: **Exploratory** · frames: human · acts: AI · learns: human (looks, chooses and corrects)

Where the idea comes from: Boris Cherny asks Claude for artifacts and videos that explain code and complex systems, and has started keeping design principles in the repository, in `docs/DESIGN.md` (tips 11 and 8 of his thread of 23 Dec 2026, https://x.com/bcherny/status/2135821781680509089). The `progress` and `mockup` modes are added by this kit.

## 0. Choose the mode

| Mode | When | What it carries |
|---|---|---|
| `progress` (default) | Long work, or when you come back after a while | What was asked · done · in progress · left · **what needs your decision** · lint result |
| `mockup <what>` | Before building something that will be seen or that changes the wiki a lot | 2 or 3 variants side by side, with what each one gains and loses |
| `explain <page or topic>` | A topic that is hard to grasp by reading | The essentials on top, a drawing or table that shows it, and the detail folded |

## 1. Gather the data

- Read all of `DESIGN.md`. If it does not exist, say so and offer `/style`.
- `progress`: what is done comes from `wiki/log.md`, from the files on disk and from `python3 scripts/lint.py . --json`, not from memory. What was not checked is marked "not checked".
- `explain`: only what the wiki says, with its `(raw/...)` citation (MAESTRO rule 10).
- `mockup`: filler data is labeled "example".

## 2. Draw

- A single HTML file: `views/YYYY-MM-DD-<name>.html`, in kebab-case without accents. If there is already a view of the same matter, update it instead of creating another.
- Copy the `:root` block from `DESIGN.md` and use only its variables. Nothing from the internet: no fonts, images or scripts.
- Meet the "Before showing it" list in `DESIGN.md`.

## 3. Check and show

```bash
python3 scripts/lint.py .
```

- Fix `view_uses_network`, `view_stray_color` and `low_contrast` before showing it.
- Give the path of the file. If your environment can publish artifacts, offer it: **publishing takes the content off the machine, so wait for the OK**.
- In `explain`, before showing it, ask a new subagent to read it as someone who does not know the topic: what it understood, which word came up unexplained and where it got lost. Fix that. If you cannot launch one, say so.
- Deliver with a short table, "Decision · Other options · Why", of what you decided that was not in the request (6 rows at most), and one line with what was not checked. It goes in the chat, not on the page.
- End with a single question: what to change or which variant goes on.

## 4. Afterwards

- A view is a copy to look at: the truth stays in `wiki/`. It is never cited as a source and it can be deleted.
- If the user's correction applies to every view, propose writing it in `DESIGN.md` (as a diff).
