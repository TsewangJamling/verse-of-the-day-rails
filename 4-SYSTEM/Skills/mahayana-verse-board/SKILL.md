---
name: mahayana-verse-board
description: Verse of the day for the Mahayana stream from Chinese sources. Claude proposes only the best candidates; a human alone approves (types `> Approved`). Approved verses are dated and translated into English, modern Traditional Chinese, Simplified Chinese and Vietnamese.
---

# Mahayana verse board

**Hard rule, for every tradition: Claude proposes, a human approves.** Only a person typing `> Approved` under a heading in `3-TRANSFORMATIONS/Mahayana/Candidates.md` approves a verse. Claude never adds, changes or infers that mark and never builds a week from unmarked verses.

One Chinese verse a day. The source line is the original Chinese, kept whole and copied from `1-SOURCES/Text/Chinese Source Text/` (never typed from memory). Shipped languages: English, modern Traditional Chinese rewrite, Simplified Chinese (converted from the rewrite with opencc `t2s`), Vietnamese. All are Claude drafts labelled "Claude draft · check with a fluent reader". Use is non-commercial; CBETA texts are CC BY-NC-SA.

## Sources (Chinese Source Text)
Chinese Mahayana sutras come first and must appear regularly: Diamond Sutra, Lotus Sutra, Amitabha Sutra, Sutra of Bequeathed Teachings, Eight Realizations, Vimalakirti. Also the Dharmapada T210 and the four Agamas (verses and short sayings). Rotate across them; do not default to T210.

## Criteria for a candidate (all must hold)
- The Buddha is the speaker. Drop words of Vimalakirti, bodhisattvas, devas, disciples or narrators.
- One whole verse (a four-line stanza) or ONE self-contained sentence, quoted in full, readable alone.
- Short: the English fits about 125 characters on the card; the Chinese is up to about 45 characters.
- Plain, useful teaching for a general Buddhist reader. Ecumenical wording (bodhicitta = awakening mind).
- Not already used, not in `skip.txt`, and its theme is not near the same theme within 4 days.
- Verified verbatim in the source file. Never write Chinese from memory.

## Routine
1. Propose: run `python3 -I scan_zh.py <vault> <outdir>` from this skill's folder (writes `zh_pool.json`: 4-clause verses and sentences; the pool is regenerated each time, never stored; check the speaker from each `lead` line), screen by the criteria, show the best 8 to 10 in `Candidates.md` under **To decide**, each with Chinese source and an own English draft. Put rejected finds in `Units/skip.txt`.
2. The person marks each: `> Approved`, `> On hold`, `> Rejected`.
3. On update: move approved ones up, write the modern Traditional rewrite, English, Simplified and Vietnamese (each at most 350 characters), and build the Week note (Wednesday to Tuesday; first set 4 to 8 Dec 2026 = `Week 2026-49 (Dec 2026).md`) with dates. After a week is built, prepare the next week's candidates automatically. Then remove every verse that now has a date in a Week note from `Candidates.md`, so a used verse never stays in the list.
4. Same date rules as Theravada: same theme not within 4 days, different themes in a week.
5. Only the used list `3-TRANSFORMATIONS/used.md` decides what is used (Mahayana: none before 4 Dec).

## Source names (Theravada format, at the end of each verse)
The Sanskrit-name and short-name scheme is for Vajrayana only. Mahayana follows the Theravada layout: the source name is the LAST line of every verse block, for the Chinese source and every translation, with the Taishō number.
- Chinese source and Traditional Chinese: `《法句經》T210`; Simplified: `《法句经》T210`.
- English: `Dharmapada T210`; Vietnamese: `Kinh Pháp Cú T210`.
- Names in use: T210 Dharmapada / 《法句經》 / Kinh Pháp Cú; T235 Diamond Sūtra / 《金剛經》 / Kinh Kim Cang; T389 Sūtra of Bequeathed Teachings / 《佛遺教經》 / Kinh Di Giáo; T779 Sūtra on the Eight Realizations / 《八大人覺經》 / Kinh Bát Đại Nhân Giác. Flag any Vietnamese name you are unsure of.
- Sanskrit titles: Chinese-canon texts are named in the language they come from, so the source line never carries a Sanskrit title, only the name and the Taishō number. Mention a Sanskrit title only in a note, and only if one is actually attested. Never use a reconstructed title. If none is attested, a note may say "no Sanskrit original known". T389 survives only in Chinese and is widely thought to be a Chinese composition, so it gets no Sanskrit title.
- Week note: the Week 1 file is the model layout (Chinese source, English, Traditional rewrite, Simplified, Vietnamese).
- **Variety priority (Tenzin, 21 Dec 2026):** the aim is different themes AND different sources in a week. Theme is the stricter rule: the same theme never twice in a week. Source (text / sūtra / Toh) is the softer rule: aim for a different source every day, but when the approved verses force a repeat, repeating a source is better than repeating a theme. A source may repeat in a week, never on consecutive days and as far apart as the verses allow. Never hold a card back only because a source repeats. This replaces the earlier "at least 3 days apart" rule. Search the whole source text for different sūtras first (Chinese Mahayana sūtras, Dharmapada, Āgamas, Lotus); Dharmapada T210 is the easy default, so it is the one to limit.
- Scope note: the Āgama files hold prose only (their verses are not in the CBETA import), so Āgama candidates are single self-contained Buddha sentences. Lotus gāthās spoken by the Buddha (`爾時世尊欲重宣此義，而說偈言`) are good sources; check the lead-in so the speaker is the Buddha, not Mañjuśrī, Śāriputra or others.

## Week names
Weeks are named `Week <YYYY>-<NN> (<Mon> <YYYY>)`: Week 2026-49 (Dec 2026) = 4 to 8 Dec 2026, then Week 2026-50 (Dec 2026), and so on. A week spanning two months takes the month with more of its days; across two years, the year with more of its days, and the number restarts at 1. File names put the year before a two-digit week number so they sort by date: `Week 2026-52 (Dec 2026)`, then `Week 2027-01 (Jan 2027)` (Tenzin, 28 Dec 2026).
- English names never start with "Chinese" (write `Dharmapada T210`, not `Chinese Dharmapada`). The Taishō number and the spelling (Dharmapada, not Dhammapada) already tell it apart from the Pali Dhammapada.

- Capitals: every line of the English and Vietnamese verse starts with a capital letter, also in the middle of a sentence (for example `Those who are never content` / `Are dissatisfied even in a heavenly palace.`), in candidates and Week notes alike. No double quotation marks in English text.
- No `~` sign anywhere: the source name is simply the last line of each verse block, with no prefix.
- No brackets in source names: `Dharmapada T210`, `Kinh Pháp Cú T210`, `《法句經》T210`, like Theravada (`Dīgha Nikāya 31:4`).

- **Full weeks only:** build a Week card only when every day in it has an approved verse (5 for Week 49, 7 after). With fewer approved, build nothing; keep them in Approved and tell Tenzin how many are still needed.

- **Skills live in this vault.** Run the skill from its folder in `4-SYSTEM/Skills/`, never from another copy. Save every improvement to the skill, its scripts and `3-TRANSFORMATIONS/design.md` back into the vault, and add a line to `4-SYSTEM/Skills/Changelog.md`.

## Used, rejected and held verses (same in all three traditions)
- **Used:** once a verse is dated in a Week note it is removed from `Candidates.md`. A used verse never stays in the list.
- **Used-verse check (15 Dec 2026):** `3-TRANSFORMATIONS/Mahayana/Used Index Mahayana.md` lists every verse dated in a Week note of this tradition (each tradition has its own index in its own folder). Before proposing candidates, and before counting approved verses, run `python3 -I 4-SYSTEM/Skills/check_used.py <vault>`; it compares the opening of each Candidates block with the index, the Week notes and `used.md`. A block reported ALREADY USED is removed and not counted. After building a Week note, run it with `--update` so the index is current. Also put 8 to 10 undecided candidates in Candidates (not only approved ones), so Tenzin has a real choice.
- **Rejected:** if Tenzin is unhappy with a verse, even after approving it or after it has a date, he types `> Rejected` under it (in Candidates or in the Week note). It moves to `3-TRANSFORMATIONS/Mahayana/Rejected/Rejected.md` and is never proposed again. A dated verse's day is freed and refilled from Approved at the next update; with nothing approved, the day stays open until a new verse is approved.
- **On hold:** `> On hold` sends the verse back to the main pool. It is recorded in `3-TRANSFORMATIONS/Mahayana/On Hold/Held.md` with its text and a line `Held on YYYY-MM-DD`. It is not proposed again for 60 days; after that it can come back as a candidate. `> Release` under it in Held.md brings it back sooner.
- On update Claude moves each marked block by hand into those files (adding the `Held on` date) and the scanner (`scan_zh.py`) leaves out Week-note verses, rejected verses and holds younger than 60 days.

## Commit sync (hold and reject happen on commit)
A git post-commit hook (`4-SYSTEM/hooks/post-commit`, switched on once with `git config core.hooksPath 4-SYSTEM/hooks`) runs `4-SYSTEM/Skills/commit_sync.py` after every commit. It acts on the `> On hold` and `> Rejected` marks Tenzin committed: Theravada through `build_board.py`; Mahayana and Vajrayana by moving the verse out of `Candidates.md` into `On Hold/Held.md` or `Rejected/Rejected.md`, and removing verses already dated in a Week note. A verse marked held or rejected inside a Mahayana or Vajrayana Week card is moved the same way, and its day stays in the card as `OPEN` for Claude to refill. `> Release` typed under a verse in `On Hold/Held.md` puts it back into `Candidates.md` on the next commit. It cannot approve, translate or build weeks: those need Claude, who does them when Tenzin asks. If the hook is not switched on, do the same moves by hand at the next update. Log: `.git/sync-log.txt`.

## Candidate floor and variety (all three traditions; Tenzin, 21 Dec 2026)
- **Floor:** `Candidates.md` always holds at least 8 undecided verses (aim for 10), counted WITHOUT the approved ones. Approved verses waiting never count towards the 8, and a week waiting on approvals never excuses a short list. Check at the start of every message about the board and again after every update (approval, build, hold, reject); if the list is short, top it up in the same turn, before the card or the report. It is never a note to mention for later.
- **Check:** `python3 -I 4-SYSTEM/Skills/check_used.py <vault>` prints a BOARD HEALTH line per tradition (approved, undecided, themes, sources, and whether a week can be built from the approved verses) and fails when a list is below the floor, has repeated themes or too many from one source.
- **Variety of the list:** it must let Tenzin build a good week from ANY 7 he approves, because he can only approve what is shown. All undecided candidates have different themes, also different from the themes of approved verses waiting. At most 2 undecided from one source; for Mahayana at most 2 from Dharmapada T210, the rest from the Diamond, Lotus, Amitabha, Bequeathed Teachings, Eight Realizations, Vimalakirti and the Āgamas. At least 5 different sources among the 8 to 10. Count the approved verses waiting too: when they already lean on one source, propose nothing more from it and draw on other sources. Before showing the list, run the 7-day test: whichever 7 are picked, the themes differ and no source lands on two consecutive days.
- **Before reporting a shortfall,** test the week with the variety rule above (source repeats allowed). Report a shortfall only when it is real, with the real count.
- Candidates that are prose, depend on earlier text ("he", "this", a half simile), or repeat a used verse in near-identical words are dropped before showing, never shown to make up numbers.

## Standing step: approvals become a week card
Whenever Tenzin writes about the verse board (or says he approved or committed), first check `Candidates.md` in all three traditions. Run `python3 -I 4-SYSTEM/Skills/check_used.py <vault>` and read its BOARD HEALTH lines; a tradition below the candidate floor is topped up in this same turn, before the card or the report. If a tradition has enough approved verses for a full week (5 for Week 49, 7 after; `> Approved` or `> Approve` both count), do the whole job without being asked again: translate the verses, build the next Week card with dates, remove the used verses from Candidates, and prepare the next candidates. Tell Tenzin in a line which week card is ready. With fewer approved than a full week, build nothing and say how many more are needed.

**Language order in every Week card (all three traditions):** after the source language (Pali, Chinese or Tibetan), the translations always come in this order: English, Tibetan, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian, Thai, Burmese, Vietnamese, Marathi, Sinhala, Bengali. A tradition may have only some of these languages; keep the same relative order and skip the missing ones. Never reorder otherwise.
