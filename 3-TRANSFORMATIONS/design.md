---
name: design
description: Design and decisions for the three-tradition verse-of-the-day system (Theravada, Mahayana, Vajrayana)
sources: [chat]
---

# Three traditions: design and decisions

## Streams
- Three parallel daily streams, one verse a day each: Theravada, Mahayana, Vajrayana.
- Build Theravada first. Criteria for the other two are set during that build.
- Weeks run Wednesday to Tuesday. New sets begin 4-8 Dec, then 9-15 Dec, and so on.

## Languages
- Theravada (Pali source): English, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian, Thai, Burmese, Vietnamese, Marathi, and from 7 Dec 2026 also Sinhala and Bengali (earlier verses unchanged).
- Mahayana (Chinese source): English, Traditional Chinese, Simplified Chinese, Vietnamese.
- Vajrayana (Tibetan source): English, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian.
- If the repo already has a translation of the source verse, use it.
- Chinese style: Theravada and Vajrayana Chinese follow `4-SYSTEM/Skills/chinese-translation-style.md` (from Week 50). Mahayana Chinese is unchanged. Source-name lines are unchanged in all three.

## Source line
- Theravada: the Pali.
- Mahayana: the original Chinese as the source line, plus a modern Traditional Chinese rewrite. Simplified is converted from the rewrite.
- Vajrayana: the original Tibetan verse as the source line. No modern Tibetan rewrite.

## Copyright
- Use is non-commercial.
- 84000 English is never shipped. Vajrayana English is our own, written from the Tibetan in the style of 84000, with 84000 as reference only.
- Vajrayana: for every verse, check `1-SOURCES/Translations/en-toh<N>-84000.md` once before writing the English (context, meaning, notes, edition variants), take the day-heading English title from it, then write our own version from the Tibetan. Degé wins over 84000 where they differ; say so in chat. Added 15 Dec 2026.
- Anything with even slight copyright doubt is avoided.

## Approval flow (all three traditions)
- Claude proposes only the best candidates. A human alone approves, by typing `> Approved` in the file. Claude never approves, marks or infers approval for any verse, in any tradition.
- Candidates are screened first: the Buddha speaks, a whole self-contained verse, short enough, source-verified, nothing used before.
- Tenzin marks candidates Approved, On hold or Rejected. Only approved verses get a date, and are then translated.
- When a week is built, the next week's candidates are prepared automatically.
- Extra approved verses carry over to the next set.
- English text carries no double quotes.
- One Candidates file holds the approved verses. A week of 7 is built from it automatically, with dates.

## Folders
- 1-SOURCES: source texts and translations only.
- 3-TRANSFORMATIONS: Theravada, Mahayana, Vajrayana, and used.md.
- 4-SYSTEM: the merged skills.
- 0-INBOX and 2-RAILS: left empty.

## Naming and layout rules (all three traditions)
- Week files: `Week <YYYY>-<NN> (<Mon> <YYYY>).md`; 4 to 8 Dec 2026 = Week 2026-49 (Dec 2026), then 50, 51 and so on. Month or year with the majority of the week's days; the number restarts at 1 in a new year. File names put the year before a two-digit week number so they sort by date: `Week 2026-52 (Dec 2026)`, then `Week 2027-01 (Jan 2027)` (Tenzin, 28 Dec 2026).
- The source name is the last line of every verse block (source verse and each translation). Theravada: e.g. `Dīgha Nikāya 31:4`. Mahayana: e.g. `Dharmapada (T210)`, never "Chinese Dharmapada". Vajrayana: short Tibetan name after the Tibetan verse, Sanskrit equivalent in the translations, with the table of approved names in its skill.
- Every line of English (and Vietnamese) starts with a capital letter.
- Tibetan: double shad `།།` on every line only in the Week card and only for ཚིགས་བཅད། stanzas; candidates keep the source punctuation. Verses of 4 to 6 lines; the Tibetan and every translation at most 350 characters.
- **Variety priority (Tenzin, 21 Dec 2026):** the aim is different themes AND different sources in a week. Theme is the stricter rule: the same theme never twice in a week. Source (text / sūtra / Toh) is the softer rule: aim for a different source every day, but when the approved verses force a repeat, repeating a source is better than repeating a theme. A source may repeat in a week, never on consecutive days and as far apart as the verses allow. Never hold a card back only because a source repeats. This replaces the earlier "at least 3 days apart" rule.
- Candidate floor (21 Dec 2026): each tradition's Candidates.md holds at least 8 undecided verses (aim 10), not counting approved ones, with different themes and at most 2 from one source (Vajrayana: one per Toh), at least 5 different sources. Checked by `check_used.py` (BOARD HEALTH) at the start of every board message and topped up in the same turn.
- The skills live in `4-SYSTEM/Skills/`; keep them updated whenever a rule changes.
- No `~` sign anywhere: the source name is simply the last line of each verse block, with no prefix.
- No brackets and no `~` in source names; the source name is plain text on the last line of each verse block.

- A Week card is built only when approved verses exist for every day in it. Fewer than that: no card, the approved verses wait in Candidates.

- Skills live in `4-SYSTEM/Skills/` in this vault. Claude runs them from there and stores every improvement there, with a line in `Changelog.md`.
- A verse leaves Candidates once it is dated in a Week note. `> Rejected` (even after approval) sends it to `<Tradition>/Rejected/Rejected.md`, never to be proposed again. `> On hold` sends it back to the main pool via `<Tradition>/On Hold/Held.md`, with the date; it can be proposed again after 60 days. Same in all three traditions.
- A git post-commit hook applies `> On hold` and `> Rejected` marks on commit (see the skills, "Commit sync"). Approving, translating and building weeks still need Claude.
- Vajrayana: before building a week card, Claude lists the sūtras that still need a short Tibetan name; Tenzin gives the names; then the card is built.
- Standing step, all three traditions: when 7 days are approved in a tradition, Claude builds its next Week card (Vajrayana: after Tenzin has shortened the long sūtra names).

- **Hand-edited English (Theravada):** the Sujato English often needs small edits, and Tenzin makes them by hand, in Candidates or in Week cards, at any time. Those edits are final. Never regenerate, overwrite or "fix" an English block from the source when updating, moving, filling or rebuilding; copy the block exactly as it stands in the file. A block that starts `**English** (Bhikkhu Sujato, CC0) manually modified` has been edited; keep that label. `build_board.py --fill` keeps an existing English block verbatim. Translate the other languages from the edited English where it differs from Sujato.

- Tibetan verse punctuation in the Week card (Tenzin's rule): in a ཚིགས་བཅད། stanza every line ends with a double shad `།།`, except a line whose last letter is ག, ཀ or ཤ: there the letter itself carries the stop, so write one space and a single shad (for example `གང་དག་ཅིག །`). Apply this when building the Week card, to every line of the stanza. The source files and `Candidates.md` stay exactly as in the source. Tenzin may also fix these by hand; keep his version. Not for ཚིགས་ལྷུག verses.
