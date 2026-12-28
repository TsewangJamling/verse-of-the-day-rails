---
name: theravada-verse-board
description: Verse of the day for the Theravada tradition from all Pali texts (Dhp, Ud, Iti, Snp, DN, MN, SN, AN). Propose candidates, mark Approved / On hold / Rejected, then date and translate approved verses into ten languages.
---

# Theravada verse board

**Hard rule: Claude never approves a verse.** Only the user, by typing `> Approved` under the heading in Candidates.md, approves. Claude never adds, changes or infers that mark, and never builds a week from verses the user has not marked. After a week is built, Claude prepares the next candidates automatically. Candidate English text has no “ ” double quotes.

One Pali verse a day, taken from every Pali text in `1-SOURCES/Text/Pali Source Text/`, not only the Dhammapada. Pali and English (Bhikkhu Sujato, CC0) are copied from the repo. The other languages are Claude drafts. Only approved verses get a date and a translation.

## Where things are
- `3-TRANSFORMATIONS/Theravada/Candidates.md`: the one file Tenzin works in. Section **Approved** (ready for a week) and **To decide**.
- `3-TRANSFORMATIONS/Theravada/Week YYYY-NN (Mon YYYY).md`, e.g. `Week 2026-49 (Dec 2026).md` = 4 to 8 Dec 2026: built by the script, with dates; later weeks run Wednesday to Tuesday.
- `3-TRANSFORMATIONS/Theravada/Units/`: `pool.json` (every verse found by the scanner), `used.txt` (verses already used, never propose), `Board.md` (calendar, kept by the script), `Rejected.md`.
- `3-TRANSFORMATIONS/Theravada/Rejected/Rejected.md`: rejected verses. `3-TRANSFORMATIONS/Theravada/On Hold/Held.md`: held verses with their date.
- `3-TRANSFORMATIONS/used.md`: the human-readable used list for all three traditions.
- Scripts live in `4-SYSTEM/Skills/theravada-verse-board/`. Stage them, run with `python3 -I`, and write changed files back. Ask Tenzin to close the notes in Obsidian first.
- Never edit anything in `1-SOURCES/`.

## Routine (Tenzin only types the marks)
1. **Ask for the next week.** Run `python3 -I build_board.py <Theravada/Units> --propose`. It adds about 8 to 10 candidates to **To decide**, spread across the eight texts, no same theme near a dated day, nothing in `used.txt`.
   - Then read each proposed verse in `pool.json` and fix problems before showing it: check the Buddha is the speaker (see the ⚠ line), drop fragments, and correct the Theme line if the keyword theme is wrong.
2. **Tenzin marks each candidate** under its heading: `> Approved`, `> On hold` or `> Rejected`.
3. **Ask to update.** Run the script again. Approved verses move to **Approved**. Translate each new approved verse into the nine languages (see below) and run it with `--fill FILE.json`. When there are enough approved and translated verses for the next week (5 for the first week, 7 after), it builds the next Week note with dates.
   - Rejecting or holding a dated verse in a Week note frees its day; the next update refills it from Approved.
   - A typed `Published on DD/MM/YYYY` is kept as the verse's date.

## Translating (approved verses only)
Write a JSON file `{ "<uid>": {"zh","hi","ne","ru","th","my","vi","mr","si","bn"} }` where uid is the id in the heading's script form (`dhp86`, `ud5.6:20`, `sn7.17:2`). `zh` is Traditional Chinese; Simplified is made from it by `opencc t2s`.
- Translate from the Pali with the English as reference. Keep the verse line breaks.
- **Chinese (`zh`) follows `4-SYSTEM/Skills/chinese-translation-style.md`** (from Week 50, Tenzin, 7 Dec 2026): fixed meter per verse (5 characters; 7 if 5 would lose a key word), one Pali line = one Chinese line, ，。 couplets, classical rhythm with everyday words, canon wording where a Chinese parallel is confirmed. The source-name line is unchanged (e.g. `增支部 5.31:9`). Simplified comes from `opencc t2s`; the script then sets 瞋→嗔 and 著→着.
- Before running with `--fill`, install the converter once per session: `pip install --break-system-packages opencc-python-reimplemented` (the script needs `opencc` for Simplified Chinese).
- Never use `--partial`. A week is built only when every day has an approved verse. If a dated verse is rejected or held later, its day is refilled from Approved at the next update.
- After the update, check that the Week note has every day and that `Units/Board.md` lists no open days for it.
- Every translation is at most 350 characters. Check with `python3 -I check_lengths.py <Week file>`.
- **Sinhala (`si`) and Bengali (`bn`)** are added to every verse dated 7 Dec 2026 or later (Tenzin, 6 Dec 2026). Verses dated before 7 Dec stay as they are. They come last on the card, after Marathi; the source name in Sinhala script (ASCII digits) and in Bengali script (Bengali digits). Always include `si` and `bn` in the fill file.
- Vietnamese is a Claude draft here (the repo has no Vietnamese). Marathi uses Devanagari.
- Titles and numerals are added by the script (Thai, Burmese and Devanagari numerals).
- Each draft is labelled "Claude draft · check with a fluent reader". Never mark anything complete.

## Rules
- The Buddha must be the speaker. Dhp, Ud and Iti are the Buddha's. In Snp, DN, MN, SN and AN the scanner reads the lead-in line and flags `likely` or `unclear`; read the context before showing the verse. Drop verses spoken by devas, monks or others.
- A verse is kept whole. Never join lines from different places.
- Ecumenical wording. Use plain modern language in every translation.
- Date rules in the script: same theme not within 4 days, different themes in a week, near-identical wording 14 days apart.

## Re-scan after the source texts change
`python3 -I scan_pali.py <1-SOURCES folder> <Theravada/Units/pool.json>` rebuilds the pool from the eight Pali texts and Sujato's English.

## Other traditions
Mahayana (Chinese source) and Vajrayana (Tibetan source) get their own skills once their criteria are set. They share the board script's flow and calendar.

## Source name placement
In every Week note the source name (e.g. `Dīgha Nikāya 31:4`, in each language's script) is the LAST line of each verse block, for the Pali and every translation, never above the verse.

## Week names
Weeks are named `Week <YYYY>-<NN> (<Mon> <YYYY>)`. 4 to 8 Dec 2026 is Week 2026-49 (Dec 2026), the next is Week 2026-50 (Dec 2026), and so on. A week that spans two months takes the month with more of its days; across two years, the year with more of its days, and the number restarts at 1. The script does this (`wlabel`). File names put the year before a two-digit week number so they sort by date: `Week 2026-52 (Dec 2026)`, then `Week 2027-01 (Jan 2027)` (Tenzin, 28 Dec 2026).

## Shared rules (all three traditions)
- Every line of the English (and Vietnamese) verse starts with a capital letter; no double quotation marks in English.
- **Variety priority (Tenzin, 21 Dec 2026):** the aim is different themes AND different sources in a week. Theme is the stricter rule: the same theme never twice in a week. Source (text / sūtra / Toh) is the softer rule: aim for a different source every day, but when the approved verses force a repeat, repeating a source is better than repeating a theme. A source may repeat in a week, never on consecutive days and as far apart as the verses allow. Never hold a card back only because a source repeats. This replaces the earlier "at least 3 days apart" rule.
- Never approve for the human; when a week is built, prepare the next candidates automatically; extra approved verses carry over.
- Every translation at most 350 characters.
- No `~` sign anywhere: the source name is simply the last line of each verse block, with no prefix.
- No brackets and no `~` in source names; the source name is plain text on the last line of each verse block.

- **Full weeks only:** build a Week card only when every day in it has an approved verse (5 for Week 49, 7 after). With fewer approved, build nothing; keep them in Approved and tell Tenzin how many are still needed.

- **Skills live in this vault.** Run the skill from its folder in `4-SYSTEM/Skills/`, never from another copy. Save every improvement to the skill, its scripts and `3-TRANSFORMATIONS/design.md` back into the vault, and add a line to `4-SYSTEM/Skills/Changelog.md`.

## Used, rejected and held verses (same in all three traditions)
- **Used:** once a verse is dated in a Week note it is removed from `Candidates.md`. A used verse never stays in the list.
- **Used-verse check (15 Dec 2026):** `3-TRANSFORMATIONS/Theravada/Used Index Theravada.md` lists every verse dated in a Week note of this tradition (each tradition has its own index in its own folder). Before proposing candidates, and before counting approved verses, run `python3 -I 4-SYSTEM/Skills/check_used.py <vault>`; it compares the opening of each Candidates block with the index, the Week notes and `used.md`. A block reported ALREADY USED is removed and not counted. After building a Week note, run it with `--update` so the index is current. Also put 8 to 10 undecided candidates in Candidates (not only approved ones), so Tenzin has a real choice.
- **Rejected:** if Tenzin is unhappy with a verse, even after approving it or after it has a date, he types `> Rejected` under it (in Candidates or in the Week note). It moves to `3-TRANSFORMATIONS/Theravada/Rejected/Rejected.md` and is never proposed again. A dated verse's day is freed and refilled from Approved at the next update; with nothing approved, the day stays open until a new verse is approved.
- **On hold:** `> On hold` sends the verse back to the main pool. It is recorded in `3-TRANSFORMATIONS/Theravada/On Hold/Held.md` with its text and a line `Held on YYYY-MM-DD`. It is not proposed again for 60 days; after that it can come back as a candidate. `> Release` under it in Held.md brings it back sooner.
- The script does all of this on update (`build_board.py`: `HELD_DAYS = 60`).

## Commit sync (hold and reject happen on commit)
A git post-commit hook (`4-SYSTEM/hooks/post-commit`, switched on once with `git config core.hooksPath 4-SYSTEM/hooks`) runs `4-SYSTEM/Skills/commit_sync.py` after every commit. It acts on the `> On hold` and `> Rejected` marks Tenzin committed: Theravada through `build_board.py`; Mahayana and Vajrayana by moving the verse out of `Candidates.md` into `On Hold/Held.md` or `Rejected/Rejected.md`, and removing verses already dated in a Week note. A verse marked held or rejected inside a Mahayana or Vajrayana Week card is moved the same way, and its day stays in the card as `OPEN` for Claude to refill. `> Release` typed under a verse in `On Hold/Held.md` puts it back into `Candidates.md` on the next commit. It cannot approve, translate or build weeks: those need Claude, who does them when Tenzin asks. If the hook is not switched on, do the same moves by hand at the next update. Log: `.git/sync-log.txt`.

## Candidate floor and variety (all three traditions; Tenzin, 21 Dec 2026)
- **Floor:** `Candidates.md` always holds at least 8 undecided verses (aim for 10), counted WITHOUT the approved ones. Approved verses waiting never count towards the 8, and a week waiting on approvals never excuses a short list. Check at the start of every message about the board and again after every update (approval, build, hold, reject); if the list is short, top it up in the same turn, before the card or the report. It is never a note to mention for later.
- **Check:** `python3 -I 4-SYSTEM/Skills/check_used.py <vault>` prints a BOARD HEALTH line per tradition (approved, undecided, themes, sources, and whether a week can be built from the approved verses) and fails when a list is below the floor, has repeated themes or too many from one source.
- **Variety of the list:** it must let Tenzin build a good week from ANY 7 he approves, because he can only approve what is shown. All undecided candidates have different themes, also different from the themes of approved verses waiting. At most 2 undecided from one text (Dhp, Ud, Iti, Snp, DN, MN, SN, AN), so the 8 to 10 spread over at least 5 texts. Run `build_board.py ... --propose` on every update (since 21 Dec 2026 it counts only undecided verses, so approved ones no longer crowd out proposals). At least 5 different sources among the 8 to 10. Count the approved verses waiting too: when they already lean on one source, propose nothing more from it and draw on other sources. Before showing the list, run the 7-day test: whichever 7 are picked, the themes differ and no source lands on two consecutive days.
- **Before reporting a shortfall,** test the week with the variety rule above (source repeats allowed). Report a shortfall only when it is real, with the real count.
- Candidates that are prose, depend on earlier text ("he", "this", a half simile), or repeat a used verse in near-identical words are dropped before showing, never shown to make up numbers.

## Standing step: approvals become a week card
Whenever Tenzin writes about the verse board (or says he approved or committed), first check `Candidates.md` in all three traditions. Run `python3 -I 4-SYSTEM/Skills/check_used.py <vault>` and read its BOARD HEALTH lines; a tradition below the candidate floor is topped up in this same turn, before the card or the report. If a tradition has enough approved verses for a full week (5 for Week 49, 7 after; `> Approved` or `> Approve` both count), do the whole job without being asked again: translate the verses, build the next Week card with dates, remove the used verses from Candidates, and prepare the next candidates. Tell Tenzin in a line which week card is ready. With fewer approved than a full week, build nothing and say how many more are needed.

**Hand-edited English (Theravada):** the Sujato English often needs small edits, and Tenzin makes them by hand, in Candidates or in Week cards, at any time. Those edits are final. Never regenerate, overwrite or "fix" an English block from the source when updating, moving, filling or rebuilding; copy the block exactly as it stands in the file. A block that starts `**English** (Bhikkhu Sujato, CC0) manually modified` has been edited; keep that label. `build_board.py --fill` keeps an existing English block verbatim. Translate the other languages from the edited English where it differs from Sujato.
