# Skill Shelf

A small collection of standalone [Claude skills](https://claude.com/docs/skills/overview): useful, self-contained workflows that do not belong to a larger project. Each skill lives in its own folder under `skills/`, follows the open [Agent Skills specification](https://agentskills.io/specification), is tested before release, and is licensed under MIT.

## Skills

| Skill | What it does | Status |
|---|---|---|
| [`handover`](skills/handover/SKILL.md) | Writes, updates or resumes a structured `HANDOFF.md`, so complex work can continue in a fresh chat, a new session or with another person. The file has a fixed order: goal, where we are, files, changelog, what went wrong and why, next steps, and a resume prompt. | v1.0 |

## Installation

**Claude apps (web, desktop):** download the skill folder, for example `skills/handover`, as a ZIP and upload it under *Customize → Skills*.

**Claude Code:** copy the folder into your skills directory:

```bash
# personal, available in every project
cp -r skills/handover ~/.claude/skills/handover
# or only for one project
cp -r skills/handover .claude/skills/handover
```

## Using `handover`

| You say | What happens |
|---|---|
| "Write a handover" / „Schreib eine Übergabe“ | **write:** creates `HANDOFF.md` |
| "Update the handover" / "checkpoint" | **update:** rewrites the current state, adds to the changelog and archives the previous version |
| "Pick up from HANDOFF.md" / „weitermachen“ | **resume:** reads the handover, checks the listed files, confirms the state in five lines and waits for your go |

Where the file goes:

- **With access to your project folder** (Claude Code, the desktop app with a folder): `HANDOFF.md` in the folder root, plus an archive copy in `handoffs/YYYY-MM-DD_HHMM.md`.
- **In a plain chat:** a downloadable `HANDOFF_<project>_<date>.md`.

Design choices:

- The handover is written in the language of the conversation.
- It is limited to about 1,200 words. The sections on what went wrong and on next steps are never cut.
- Causes and changes are labelled `[verified]` or `[inferred]`, so the next session knows what to trust.
- Credentials are never written to the file, and sensitive content is flagged.
- The skill only covers the current conversation. Run it **before** compacting, because detail lost to compaction cannot be recovered.

`skills/handover/scripts/check_handoff.py` checks a handover file's structure, length, evidence labels and possible credentials:

```bash
python skills/handover/scripts/check_handoff.py HANDOFF.md
```

## Tests

Each skill keeps its test cases in `evals/`, in the layout that `claude plugin eval` reads. The test inputs are synthetic and contain no real project data.

`handover` v1.0 was tested in two iterations on three cases: writing a German handover from a long chat, updating an English handover after compaction, and resuming with a missing file. Each case ran once with the skill and once without it. Independent graders checked the results against 28 assertions. In the final iteration, the run with the skill passed 28 of 28 and the run without it passed 17 of 28.

## Licence

[MIT](LICENSE)
