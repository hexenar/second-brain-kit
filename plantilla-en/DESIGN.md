# Design language

How every page that comes out of this wiki looks. Claude reads it before drawing and does not ask about what is already decided here. It is a neutral starting point: make it yours with `/style`. A new rule is written here, with its date; it does not stay in the chat.

## 1. Who it is for

- **Who reads:** whoever runs this wiki. (change it with `/style`)
- **Where:** on the phone first, then on the computer.
- **Character:** sober, clear, no ornaments.

## 2. Colors and type

This block is the only source of colors: every view copies it as is into its `<style>` and uses no others. The lint warns about a stray color and about text with a contrast below 4.5:1.

```css
:root {
  --bg: #F6F6F4;
  --surface: #FFFFFF;
  --ink: #1C1F23;
  --ink-soft: #575D66;
  --line: #D9DCE0;
  --accent: #1F5FA8;
  --on-accent: #FFFFFF;
  --good: #1E6B3F;
  --caution: #7A5200;
  --stop: #9B2A20;
  --type: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --radius: 12px;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #14171A;
    --surface: #1E2226;
    --ink: #ECEEF0;
    --ink-soft: #A9B0B8;
    --line: #353B42;
    --accent: #8DB8EC;
    --on-accent: #10233A;
    --good: #8FD3A8;
    --caution: #E6C36A;
    --stop: #F0A199;
  }
}
```

- Text at 16 px or more, line height 1.5; headings at 1.25 and 1.75 rem.
- `--accent` only for what can be tapped and for one highlighted thing per screen.
- `--good`, `--caution` and `--stop` are states: always with their word, never the color alone.

## 3. Screen

- Designed at 390 px wide, then widened. Nothing overflows sideways; a wide table scrolls inside its own frame.
- Anything tappable is 44 px or more and reachable with the keyboard, with a visible focus.
- Essentials first; detail opens on request (`<details>`). Folded content looks tappable: it carries its "+" sign.
- One section at a time: a page with several sections opens on the essentials and shows each one alone, with "Back" and a step to the next. A short page is not split.
- A long collection (images, templates, samples) is shown as thumbnails with only their names. Tapping one opens it in full, and "Back" returns to the same place in the list.
- Light and dark, both checked.
- Motion only where it explains something, and still under `prefers-reduced-motion`.

## 4. Text

- Little of it. Short sentences, one name for each thing.
- No usage instructions, no "how it was made" and no repeating what the chart already says.
- Headings and labels are written normally: no all caps and no spaced-out letters.
- A tag only for the exception: "Draft" yes, "Active" no. The states in section 2 do not count: they always carry their word.
- Text that is already validated is copied as is; it is not rewritten to make it fit.

## 5. Data

- Every figure carries its unit and its source (`raw/...` or the wiki page).
- With small groups, "30 of 36" and not just the percentage.
- What is missing is stated ("no data"); never a zero or a gap in its place.

## 6. What is not done

- Filler gradients, emojis and icons.
- Fonts, images or scripts loaded from the internet: the view opens offline.
- Colors outside the block in section 2.
- Other people's personal data, not even as an example.

## 7. Before showing it

- [ ] Seen at 390 px and on a computer, in light and dark. If it could not be looked at, say so.
- [ ] Every figure checked against its source.
- [ ] A second pass only to remove things.
- [ ] `python3 scripts/lint.py .` with no warnings on `DESIGN.md` or `views/`.

## 8. History

- Starting point from the kit (v1.2.0).
- 2026-12-25 (v1.2.1): one section at a time and collections as thumbnails (section 3); no all-caps labels and tags only for the exception (section 4).
