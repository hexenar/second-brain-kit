---
description: Create or adjust the wiki's design language (DESIGN.md) with a few questions and a sample to choose from
argument-hint: "[what to change, optional]"
---

# STYLE: $ARGUMENTS

Writes down in `DESIGN.md` how the pages of this wiki look, so it is not decided again every time.
Quadrant: **Strategic** · frames: human with AI · acts: human with AI (changes as a diff) · learns: human

## 1. Read

- Read `DESIGN.md`. What is already decided is not asked again.
- If the user brings references (screenshots, their logo, a page they like), look at them and say in one line what you take from each. Take the idea; do not copy other people's texts, photos or logos.

## 2. Ask in a single batch

Only what is missing, with a/b/c options and the recommended one as "a"; an "ok" means all "a":

1. Who reads and where.
2. Character: sober · warm · technical.
3. Accent color.
4. Type: system · system serif · one the user already owns.
5. Anything they never want to see.

## 3. Show before writing

Make `views/YYYY-MM-DD-style-sample.html` with 2 or 3 variants over **real content from the wiki**: a heading, a paragraph, a table, a notice for each state and a button, in light and dark. On this sample the lint will warn about stray colors: that is expected, because they have not been chosen yet.

## 4. Write what was chosen

- Show the change to `DESIGN.md` as a **diff** and apply it with the OK. Keep the variable names: the lint measures contrast with them.
- Add a line to "History" with the date and what changed.
- Redo the sample with the chosen variant only.

```bash
python3 scripts/lint.py .
```

On `low_contrast`, darken or lighten the color until it passes 4.5:1 and show the new one. Do not close with warnings on `DESIGN.md`.

## 5. Views that already existed

List the ones left with old colors. They are updated when they are used again, not all at once.
