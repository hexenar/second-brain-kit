# Lessons from daily use

What daily use of the kit taught. These are not vault rules (those live in `CLAUDE.md`); they are habits of whoever runs it.

1. **The script computes, the model writes.** Anything that must come out the same every time (counts, dates, integrity, calculations) goes in a tested script. The model reads the result and explains it.
2. **Write rules once.** If you catch yourself repeating an instruction in the chat, it belongs in `CLAUDE.md`. If you repeat a workflow, it becomes a slash command.
3. **Files, not pasted text.** Put the source in `raw/` and pass the path. What is pasted into the chat is neither recorded nor auditable.
4. **Plan before editing.** Ask for the plan, answer it, and only then let it write. `/ingest` already works that way.
5. **Nothing is done without evidence.** Ask it to run the lint or the tests and show you the output.
6. **Validated text is moved, not rewritten.** Text you already reviewed is copied as is. If the model "improves" it, you have to review it again.
7. **A repeated mistake becomes a rule, and the rule is born with its check** (MAESTRO rule 9).
8. **Close every session.** Before stopping: have it update what changed, record it in the log and leave you a prompt to resume in a new window. The next session starts without relying on memory.
9. **Place each operation on the decision matrix** before automating it (see `decision-rights.md`).
10. **The script proposes, you decide, the script applies.** A script that writes runs as a dry run first and shows what would change; it only writes with an explicit option (e.g. `--execute`) and keeps a copy of what it touches.
11. **Check the identity of the source first, then the figure.** Before checking a number, check that the document is the one it claims to be (title and author, or DOI). An exact figure taken from the wrong document passes any review.
12. **Counts are recounted on disk.** How many pages, sources or pending items there are is measured with a command at that moment; it is not taken from memory, from the chat or from a document that said so yesterday.
13. **A correction leaves a trail.** When a figure in the wiki does not match its source, write down what it said and what the source says (a "Divergences" section); do not overwrite it silently.
14. **Long decisions are answered with multiple choice.** To validate a long table: the full table and a few questions with a/b/c options, where "a" leaves everything as it is. An "ok" means all "a".
15. **What must not break goes in a lock, not in a text.** A written rule depends on the model remembering it; a denied permission does not. You can wait for a better model for what it half-does today, but not for a guarantee.
16. **The limit is whoever reviews.** Work is produced faster than anyone can decide on it. Prune the pending queue every so often, and do not automate something that only makes it longer.
17. **Few instructions, with their reason and no shouting.** Go over `CLAUDE.md` now and then: remove what is no longer needed, the capitals and the orders to delegate everything. One change at a time, with a copy, so you know what helped.
18. **Looking costs less than reading.** A mockup with 2 or 3 variants before building and a progress page during long work save rounds (`/show`).
19. **Design is also written once.** Colors, type and what is not done live in `DESIGN.md`. If you correct the same thing on two pages, a rule is missing there.
20. **Clarify before building.** Have it ask you what would change the result, one thing at a time and with its recommendation, until the rest no longer matters. Correcting an answer costs less than redoing a page.
21. **Ask for the list of what it decided without asking you.** On delivery, a short table: decision, other options and why. That way you correct a matter of taste before it spreads to everything else. (Idea from Thariq Shihipar, https://x.com/trq212/status/2136923689232855137)
22. **Ask what was not checked.** Before reviewing a delivery: what would be hardest to undo, what was run to check it and what was left unchecked. That is where to look first. (Idea from Addy Osmani, https://x.com/addyosmani/article/2136723307953262903)
23. **A page that explains is tested with someone who does not know.** Tests measure whether it fits and works, not whether it is understood. Have another agent, with no context, read it and say what it understood and where it got lost.
