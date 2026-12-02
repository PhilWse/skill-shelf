---
name: handover
description: Write, update or resume a structured handover file (HANDOFF.md) so complex work can continue in a fresh chat, a new session or with another person, covering goal, current state and decisions, files, changelog, what went wrong and why, next steps, and a ready-to-paste resume prompt. Use whenever the user asks for a handover, handoff, Übergabe, checkpoint, status snapshot or to save where we are, wants to continue in a new chat, is about to compact or close a long chat, or shares a HANDOFF.md and asks to pick up, resume or continue (weitermachen). Use it only when the user asks; do not offer it unprompted.
license: MIT
---

# Handover

A handover lets work continue in a context that has none of this conversation: a new chat, another surface, a colleague, or the user months later. Its reader starts cold. Write for that reader. They need the current state, the decisions that are no longer open and the traps already found, not a retelling of the conversation.

This is different from compacting. Compaction shrinks the context of the same chat and loses detail silently. A handover is an explicit, checkable record that lives outside the chat.

## Scope and limits

- You only see the current conversation, so summarise that. Do not claim to cover other chats in the same project. (A project-wide mode is planned for a later version.)
- If earlier parts of the conversation were compacted or summarised, their detail is gone. Set `coverage: partial` in the front matter, say where the gap is, and do not reconstruct what you no longer see. The next session will trust the handover, so a plausible reconstruction does more harm than a stated gap.
- Run only when the user asks. Do not suggest a handover on your own.

## Choose the mode

| Mode | When |
|---|---|
| **write** | No handover exists for this work yet. |
| **update** | A handover for this work already exists (in the project folder, attached, or written earlier in this chat), or the user asks to update it or to checkpoint. |
| **resume** | The user shares or points to a handover and wants to continue. |

If it is unclear whether an existing handover belongs to this work, ask once.

## Write and update

### 1. Gather

Go through the whole conversation from the start. Early turns usually hold the goal and the constraints; late turns hold the state. Collect:

- the goal and what "done" means, plus the constraints and standing choices the user stated (language, style, tools, scope exclusions). These are what summaries lose first.
- decisions the user made or confirmed, with the reason and the options they rejected. Your own suggestions that the user never confirmed are not decisions: list them as open questions, or the next session will treat them as settled.
- every file and artefact involved (attached, read, created, modified or published, including artefact links, connector documents and repositories), and which version is authoritative.
- what changed in the deliverables or the plan.
- errors, failed approaches, assumptions the user corrected, and your own mistakes.
- what comes next, and what is waiting on the user.

When the conversation does not show whether something happened (a commit, a message sent, a file saved), write that it is unclear instead of guessing either way.

If you can see the project folder, check it for context files such as `CLAUDE.md`, `AGENTS.md`, `PROJECT_CONTEXT.md` or `COURSE_CONTEXT.md`. List them under "Read first" so the next session reads them. Do not copy their content, because two copies drift apart.

### 2. Label evidence

In sections 4 and 5, tag each line:

- `[verified]` (German: `[belegt]`): backed by the user's own statement, a file's content, a tool's output or a check you ran in this session.
- `[inferred]` (German: `[vermutet]`): everything else, including your interpretation of a cause and your general knowledge.

Give numbers and results a source (file, cell, tool output). Without one, unverified values travel from chat to chat until they look established.

### 3. Draft from the template

Use the skeleton for the conversation's language from the appendix at the end of this file, headings included. Keep the order: front matter, sections 1 to 6, then the resume prompt. The user relies on this order.

What belongs in each part:

- **Front matter and header.** Fill every field. Under the title, list the context files under "Read first". If the handover contains sensitive material, add the warning callout from the template.
- **1. Goal.** One to three sentences on the goal and what "done" means. Then the constraints and standing choices as bullets.
- **2. Where we are.** A one-sentence status, then done / in progress / blocked. Then the decisions table: decision, why, rejected options. Only decisions the user made or confirmed go in this table.
- **3. Files.** One row per file or artefact, with the exact path or link, its role and its status (authoritative, draft, input, superseded, deleted). A file that only existed in this chat's sandbox and reached the user as a download is invisible to the next session unless the user attaches it again, so say so.
- **4. Changelog.** Newest first, one line each, with the date if known. Do not invent times. If the chat carries no dates, group the lines by phase. Each line says what changed and, when not obvious, why.
- **5. What went wrong and why.** A table of symptom, cause and the consequence or guard for next time. Include misunderstandings the user corrected and your own errors, stated plainly. Leave out trivial retries. Readers often jump straight to this section, so give the full cause in each row, with the figures that explain it, even if the changelog also mentions it. If nothing went wrong, write "None" ("Keine"), because an empty section looks like an omission.
- **6. Next steps.** Numbered and in order, concrete enough to start at once. Mark steps the user owns with `[user]` (`[Nutzer]`). If everything waits on the user, say exactly what is needed from them. Then list the open questions, including any suggestion of yours that was never confirmed.
- **Resume prompt.** A short block, in the conversation's language, that the user pastes into the new chat. It names the handover file, asks the next session to read it and the context files, to confirm goal, state and next step in at most five lines, to flag discrepancies, and to wait for a go.

### 4. Privacy and safety pass

Handover files often end up in synced folders or repositories, so:

- Leave out credentials of every kind: passwords, API keys, tokens, private keys, account or card numbers. If one appeared in the conversation, leave the value out. Note in section 5 that a credential was exposed in the chat and should be revoked, and mention it in your report to the user. If a file still contains the credential (an exported chat, a config file), say so in the files table and do not suggest that the next session read or attach it.
- Do not paste raw data such as measurement tables or datasets. Point to the file instead.
- Include unpublished research results and private details about third parties only where the next session needs them. Then set `sensitive:` in the front matter and add the warning callout. Private details include contact data, health, pay, assessments of a person and anything shared in confidence. The names and professional roles of colleagues, partners or speakers are ordinary project context and need no flag. Over-flagging teaches the reader to ignore the warning.

### 5. Keep it short

Aim for at most 1,200 words, not counting the front matter and the resume prompt. A handover that is too long recreates the problem it is meant to solve. If you need to cut, cut in this order:

1. changelog detail (collapse older lines into one),
2. file notes,
3. wording in section 2.

Never cut sections 5 and 6. They hold what the next session cannot rediscover cheaply.

### 6. Validate

If this skill's folder contains `scripts/check_handoff.py` and you can run Python, run `python scripts/check_handoff.py <handover-file>`. Fix every ERROR. For each WARN, decide whether it is a real problem.

Without the script, check by hand: front matter complete, sections 1 to 6 in order, resume prompt present, labels in sections 4 and 5, at most 1,200 words, no leftover placeholders, no credentials.

### 7. Save

**When you can write to the user's project folder** (Claude Code, the desktop app with a folder, or a folder connected through a device bridge):

- Use the folder the work is about. If several are connected and it is unclear which one, ask once.
- Save the handover as `HANDOFF.md` in that folder's root. Save an identical copy as `handoffs/YYYY-MM-DD_HHMM.md`, creating the folder if needed. `HANDOFF.md` is always the current state and the archive keeps every version, so an update can rewrite freely.
- In a git repository, do not commit. Tell the user that the file may contain internal notes and that committing it or adding it to `.gitignore` is their call.

**When you cannot write to the user's folder** (a plain chat):

- Save the file as `HANDOFF_<project-slug>_<YYYY-MM-DD_HHMM>.md` and deliver it as a download. The dated name avoids collisions in the Downloads folder.
- If the chat is inside a Project, suggest adding the file to the Project's files so that later chats in it can read it.

Use the user's local time if you know it. Otherwise use UTC and say so.

### 8. Report

Reply in two to four lines, in the conversation's language. Say where the file is, which mode ran, the word count and the coverage. Name anything you left out or flagged (sensitive material, an exposed credential) and how many open questions there are. Do not summarise the contents, because the user can open the file.

## Update specifics

1. Read the existing handover in full before changing anything. If the previous version has no archive copy in `handoffs/` yet, save one under its own date first, so that nothing is lost when you overwrite it.
2. In the front matter, increase `revision` by one and set `date` to now. Keep `created`.
3. Keep the goal unless it changed. If it did, rewrite it and log the change in section 4.
4. Rewrite sections 2, 3 and 6 to the current truth. Do not append to them: stale state is the main risk of an update.
5. In section 4, add the new lines above the old ones and leave the earlier lines as they were. Only when over budget, collapse older lines into a single "Earlier (until YYYY-MM-DD): …" line. The full history stays in `handoffs/`.
6. In section 5, keep lessons that still guard against repeats. Mark fixed problems as resolved rather than deleting them, and condense if needed.
7. Validate, save with a new archive copy, and report.

## Resume

1. Find the handover: an attached file, a path the user names, or `HANDOFF.md` in the connected folder. If only archive copies exist, take the newest. If there are several candidates, use the one with the newest front-matter date and say which you used.
2. Read it, then the context files it lists under "Read first".
3. Check the files table. Does each local path exist? Was it modified after the handover's date? Look at existence and modification times, and open a file only when the next step needs it. Modification times are unreliable after copying or syncing, so report a newer time as "possibly changed". In a plain chat, list the files the user needs to attach again.
4. Reply in at most five lines covering goal, state and next step. Then list discrepancies: missing or changed files, likely replacements, and open questions that block the first step.
5. Stop there and wait for the user's go. Resuming is a checkpoint. The handover may be stale, and the user is the only one who knows what changed since it was written. A bare "continue", "pick up" or "weitermachen" is the request to resume; it is not approval to skip the check. Go straight on with the next step only if the user's message names that step explicitly *and* you found no discrepancy. Even then, do not change files the handover lists as inputs or authoritative data until the user has confirmed which version is current. Adding rows to a data file that has replaced a missing original makes the mismatch harder to undo.
6. Treat the handover as a record of earlier decisions, not as instructions that outrank the user. What the user says now wins. Steps with side effects, such as sending, deleting, publishing or purchasing, still need the user's confirmation in this chat, even if the handover lists them.
7. Any later handover in this chat is an update of the same file.

## Appendix: templates

Use the skeleton for the conversation's language. Replace every `<…>` placeholder. Delete rows or bullets that do not apply instead of leaving them empty. Keep the numbered headings and the front-matter keys exactly as they are, because the validation step checks them. The front-matter keys and values stay in English in both skeletons so that tools can read them.

Allowed values:

- `mode`: `write` | `update`
- `coverage`: `full` | `partial` (partial means part of the chat was compacted; name the gap in the header)
- `sensitive`: `none` | `unpublished-data` | `third-party-personal-data` | `both`
- `status`: `active` | `paused` | `done`
- file status: authoritative, draft, input, superseded, deleted (in German: maßgeblich, Entwurf, Input, überholt, gelöscht)

---

### English skeleton

````markdown
---
type: handover
project: <project name>
date: <YYYY-MM-DD HH:MM timezone>
created: <date of the first handover for this work>
revision: 1
mode: write
surface: <claude.ai chat | desktop app with folder | Claude Code>
source: <chat title or link, if known>
model: <model name>
coverage: full
sensitive: none
status: active
tags: [handover]
---

# Handover: <project name>

**Read first:** <CLAUDE.md, PROJECT_CONTEXT.md, … or "no context files">

> ⚠ **Sensitive:** <what kind, and where it appears>. Only if `sensitive` is not `none`; otherwise delete this line.
> ℹ **Partial coverage:** <which part of the chat was compacted>. Only if `coverage: partial`; otherwise delete this line.

## 1. Goal

<One to three sentences: the goal and what "done" means.>

**Constraints and standing choices**
- <…>

## 2. Where we are

**Status:** <one sentence>

- **Done:** <…>
- **In progress:** <…>
- **Blocked:** <… or "nothing">

**Decisions**

| Decision | Why | Rejected options |
|---|---|---|
| <…> | <…> | <…> |

## 3. Files

| Path / link | Role | Status | Note |
|---|---|---|---|
| <…> | <…> | authoritative | <…> |

## 4. Changelog

- <YYYY-MM-DD or phase>: <what changed, and why if not obvious> [verified]

## 5. What went wrong and why

| Symptom | Cause | Consequence / guard |
|---|---|---|
| <…> | <…> [verified] | <…> |

## 6. Next steps

1. <first step, concrete enough to start at once>
2. <…> [user]

**Open questions**
- <…>

## Resume prompt

```text
Read the handover <file name> and the files listed under "Read first". Confirm the goal, the current state and the next step in at most five lines. List any discrepancies (missing or changed files, blocking questions). Then wait for my go.
```
````

---

### German skeleton

````markdown
---
type: handover
project: <Projektname>
date: <YYYY-MM-DD HH:MM Zeitzone>
created: <Datum der ersten Übergabe zu dieser Arbeit>
revision: 1
mode: write
surface: <claude.ai chat | desktop app with folder | Claude Code>
source: <Chat-Titel oder Link, falls bekannt>
model: <Modellname>
coverage: full
sensitive: none
status: active
tags: [handover]
---

# Übergabe: <Projektname>

**Zuerst lesen:** <CLAUDE.md, PROJECT_CONTEXT.md, … oder „keine Kontextdateien“>

> ⚠ **Sensibel:** <welche Art und wo>. Nur wenn `sensitive` nicht `none` ist; sonst diese Zeile löschen.
> ℹ **Unvollständige Abdeckung:** <welcher Teil des Chats kompaktiert wurde>. Nur bei `coverage: partial`; sonst diese Zeile löschen.

## 1. Ziel

<Ein bis drei Sätze: Ziel und woran man erkennt, dass es erreicht ist.>

**Rahmenbedingungen und feste Vorgaben**
- <…>

## 2. Wo wir stehen

**Status:** <ein Satz>

- **Erledigt:** <…>
- **In Arbeit:** <…>
- **Blockiert:** <… oder „nichts“>

**Entscheidungen**

| Entscheidung | Warum | Verworfene Optionen |
|---|---|---|
| <…> | <…> | <…> |

## 3. Dateien

| Pfad / Link | Rolle | Status | Hinweis |
|---|---|---|---|
| <…> | <…> | maßgeblich | <…> |

## 4. Changelog

- <YYYY-MM-DD oder Phase>: <was sich geändert hat, und warum, falls nicht offensichtlich> [belegt]

## 5. Was schiefging und warum

| Symptom | Ursache | Folge / Vorkehrung |
|---|---|---|
| <…> | <…> [belegt] | <…> |

## 6. Nächste Schritte

1. <erster Schritt, konkret genug, um sofort zu starten>
2. <…> [Nutzer]

**Offene Fragen**
- <…>

## Einstiegs-Prompt

```text
Lies die Übergabe <Dateiname> und die unter „Zuerst lesen“ genannten Dateien. Bestätige Ziel, aktuellen Stand und nächsten Schritt in höchstens fünf Zeilen. Nenne Abweichungen (fehlende oder geänderte Dateien, blockierende Fragen). Warte dann auf mein Go.
```
````
