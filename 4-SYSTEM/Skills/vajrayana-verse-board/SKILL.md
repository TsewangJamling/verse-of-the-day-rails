---
name: vajrayana-verse-board
description: Verse of the day for the Vajrayana stream from the Tibetan Kangyur sutras (many Toh numbers, not only the Udanavarga). Claude proposes only the best candidates; a human alone approves (types `> Approved`). Approved verses are dated and translated into English, Traditional and Simplified Chinese, Hindi, Nepali and Russian.
---

# Vajrayana verse board

**Hard rule, for every tradition: Claude proposes, a human approves.** Only a person typing `> Approved` under a heading in `3-TRANSFORMATIONS/Vajrayana/Candidates.md` approves a verse. Claude never adds, changes or infers that mark and never builds a week from unmarked verses.

One Tibetan verse a day. The source line is the original Degé Tibetan, copied from `1-SOURCES/Text/Tibetan Source Text/` (never typed from memory). No modern Tibetan rewrite. Shipped languages: English, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian. The English is our own, written from the Tibetan in the style of 84000, with the 84000 English only as a reference and never copied. Anything with copyright doubt is avoided. Use is non-commercial. All are Claude drafts labelled "Claude draft · check with a fluent reader".

## Scope (which Kangyur texts count)
Only the Buddha's own words, and only the sūtras: **Toh 8-30** (Prajñāpāramitā), **Toh 44** (Avataṃsaka), **Toh 45-93** (Ratnakūṭa) and **Toh 94-359** (General Sūtras, including the Udānavarga, Toh 326). Left out: the whole Tengyur, the Vinaya (Toh 1-7, for now; it may be added later), Tantra (རྒྱུད།), Dhāraṇī (གཟུངས།), and the catalogue. The thirteen late-translated sūtras (གསར་འགྱུར།, Toh 31-43) are Tibetan translations of Pali texts and belong to the Theravada side: they live in `1-SOURCES/Text/Pali Source Text/Tibetan Translations of Pali/`, never in the Vajrayana pool. `scan_bo.py` enforces this range.

A text does not need an English translation to be used (the English is our own anyway); mark in candidates when no 84000 English exists to check against, so the verse gets a closer check. To add a text, put `bo-toh<N>.md` in `1-SOURCES/Text/Tibetan Source Text/` in the same format as the others (Degé, folio ids `^p<n>`). The list of texts still missing is `4-SYSTEM/Vajrayana-sources-to-add.md`; tick off a row when its file is added.

## Sources
Mix many Toh sutras (`bo-toh<N>.md`), not only the Udanavarga (`bo-udanavarga.md`). Rotate across sutras. **Variety priority (Tenzin, 21 Dec 2026):** the aim is different themes AND different sources in a week. Theme is the stricter rule: the same theme never twice in a week. Source (text / sūtra / Toh) is the softer rule: aim for a different source every day, but when the approved verses force a repeat, repeating a source is better than repeating a theme. A source may repeat in a week, never on consecutive days and as far apart as the verses allow. Never hold a card back only because a source repeats. This replaces the earlier "at least 3 days apart" rule. Search the whole Kangyur first (`scan_bo.py` covers every `bo-toh<N>.md`) for different sūtras and themes.
The scanner marks a stanza as Buddha-spoken when the lead-in names བཅོམ་ལྡན་འདས and ends with གསུངས or བཀའ་སྩལ. Still read each lead-in: some are spoken to Indra or Brahmā, or quote others. Keep only stanzas that stand alone with no reference back to earlier text.

## Criteria for a candidate (all must hold)
- The Buddha is the speaker: the lead-in says the Blessed One spoke these verses (བཅོམ་ལྡན་འདས་ཀྱིས་ཚིགས་སུ་བཅད་པ་འདི་དག་གསུངས). Confirm against the 84000 English when it exists. Drop verses spoken by bodhisattvas, gods or others.
- One whole verse that makes sense alone; no dangling "that Buddha" references. It may be a ཚིགས་བཅད། stanza or a ཚིགས་ལྷུག verse, and may have 4, 5 or 6 lines. Do not search for 4-line stanzas only. More than 6 lines is too long: it will not fit 350 characters.
- Length: the Tibetan source and every translation must each be at most 350 characters (spaces and punctuation counted, line breaks as one space). Check this before proposing a candidate.
- Short enough for the card, plain useful teaching, ecumenical wording.
- Not in the used list (`3-TRANSFORMATIONS/used.md`: the 63 verses Tenzin pasted plus 9 Udanavarga verses) and not in `skip.txt`.
- Verified verbatim in the source file.

## Routine
1. Propose (with the 84000 check in Translation rules, item 0, for every candidate): run `python3 -I scan_bo.py <vault> <outdir>` from this skill's folder (it finds 4-line stanzas, keeps the Buddha-spoken ones, drops verses listed in `3-TRANSFORMATIONS/used.md` and the Vajrayana Week files, and writes `bo_buddha.json`; the pool is regenerated each time, never stored), then screen by the criteria: it must stand alone, with no reference back to earlier text, show the best 7 to 10 in `Candidates.md`.
2. The person marks each: `> Approved`, `> On hold`, `> Rejected`.
3. **Short-name step (every time):** when Tenzin has approved enough verses for a week, first send him the list of sūtras that have no short Tibetan name yet (full Tibetan title from the colophon, Toh number, Sanskrit title). Wait for his short names, add them to the table below, and only then write the translations and build the week card. Accept `> Approve` as well as `> Approved`.
4. On update: move approved ones up, write the translations (each at most 350 characters), build the Week note (Wednesday to Tuesday; first set 4 to 8 Dec 2026 = `Week 2026-49 (Dec 2026).md`) with dates. Prepare the next week's candidates automatically. Then remove every verse that now has a date in a Week note from `Candidates.md`, so a used verse never stays in the list.
5. Date rules as Theravada: same theme not within 4 days, different themes in a week.

## Source names (Vajrayana only; modelled on Udanavarga-rails)
Layout of an approved day in the Week note, after the Source line and the `**Tibetan title:**` line:

```
<Tibetan verse, one line per Tibetan line>
<short Tibetan name> ^bo-toh269-p18-1

#### English
<verse>
Daśadigandhakāravidhvaṃsana sūtra

#### Hindi
<verse>
दशदिगन्धकारविध्वंसन सूत्र
```
- **Candidates** show under the Source line a `**Tibetan title:**` line with the full sūtra title exactly as in the sūtra's colophon.
- **Short Tibetan name:** only Tenzin chooses it. Claude never invents one. Once chosen it goes after the Tibetan verse as its last line (no `~`) with the block id `^bo-toh<N>-<folio>-<n>`, and is added to the table below. A sūtra already in the table always reuses its names.
- **English source-name line:** the Sanskrit equivalent of the short Tibetan name, in "X sūtra" style (Toh 127: Samādhirāja sūtra, not the long colophon form), plain text, no links. Take the Sanskrit from the Tibetan colophon (`རྒྱ་གར་སྐད་དུ།`) or 84000. If the short name would clash with another sūtra, use the fuller Sanskrit and flag it.
- **Other languages:** Sanskrit transliterated into their script (Hindi, Nepali: Devanagari; Russian: Cyrillic). Traditional and Simplified Chinese: the canonical Chinese title in 《》 if known, otherwise a descriptive title flagged for Tenzin.
- The source name is the LAST line of every verse block, for the Tibetan and every translation.

### Approved short names (always reuse; add a row for each new approval)
Master list with full colophon titles and full Sanskrit: `3-TRANSFORMATIONS/Vajrayana/Sutra Short Names.md`. **That file is the master:** Tenzin may edit a name there at any time, so read it fresh every time a card is built and use the short name exactly as listed there, whatever this table says. Every new short name goes into BOTH this table and that file (same turn).
| Toh | Short Tibetan name | English | Chinese |
|---|---|---|---|
| 269 | ཕྱོགས་བཅུའི་མུན་པ་རྣམ་པར་སེལ་བའི་མདོ། | Daśadigandhakāravidhvaṃsana sūtra | 《十方除暗經》 (flagged, own wording) |
| 152 | བློ་གྲོས་རྒྱ་མཚོས་ཞུས་པའི་མདོ། | Sāgaramatiparipṛcchā sūtra | 《海意菩薩所問淨印法門經》 |
| 156 | ཀླུའི་རྒྱལ་པོ་མ་དྲོས་པས་ཞུས་པའི་མདོ། | Anavataptanāgarājaparipṛcchā sūtra | to confirm |
| 56 | བྱང་ཆུབ་སེམས་དཔའི་སྡེ་སྣོད་ཀྱི་མདོ། | Bodhisattvapiṭaka sūtra | 《菩薩藏經》 |
| 127 | ཏིང་ངེ་འཛིན་རྒྱལ་པོའི་མདོ། | Samādhirāja sūtra | 《月燈三昧經》 |
| 207 | གླང་པོའི་རྩལ་གྱི་མདོ། | Hastikakṣya sūtra | 《象腋經》 |
| 160 | ཚངས་པ་ཁྱད་པར་སེམས་ཀྱིས་ཞུས་པའི་མདོ། | Brahmaviśeṣacintiparipṛcchā sūtra (not Brahmaparipṛcchā, another sūtra) | 《思益梵天所問經》 |
| 198 | བྱམས་པ་འཇུག་པའི་མདོ། | Maitreyaprasthāna sūtra | to confirm |
| 189 | ཚངས་པའི་དཔལ་ལུང་བསྟན་པའི་མདོ། | Brahmaśrīvyākaraṇa sūtra | to confirm |
| 124 | དཀོན་མཆོག་འབྱུང་གནས་ཀྱི་མདོ། | Ratnākara sūtra | to confirm |
| 101 | དགེ་བའི་རྩ་བ་ཡོངས་སུ་འཛིན་པའི་མདོ། | Kuśalamūlasaṃparigraha sūtra | to confirm |
| 129 | ཞི་བ་རྣམ་པར་ངེས་པའི་ཏིང་ངེ་འཛིན་གྱི་མདོ། | Praśāntaviniścaya-samādhi sūtra | 《寂照神變三摩地經》 (Xuanzang) |
| 84 | བུ་མོ་རྣམ་དག་དད་པས་ཞུས་པའི་མདོ། | Vimalaśraddhāparipṛcchā sūtra | 《淨信童女所問經》 (flagged, own wording) |
| 158 | ཚངས་པས་ཞུས་པའི་མདོ། | Brahmaparipṛcchā sūtra (not Brahmaviśeṣacintiparipṛcchā, Toh 160) | 《梵天所問經》 (flagged, own wording) |
| 163 | རིན་ཆེན་དྲ་བ་ཅན་གྱིས་ཞུས་པའི་མདོ། | Ratnajāliparipṛcchā sūtra | 《寶網經》 (flagged, to confirm) |
| 165 | བདེ་བྱེད་ཀྱིས་ཞུས་པའི་མདོ། | Kṣemaṅkaraparipṛcchā sūtra | 《安樂作所問經》 (flagged, own wording) |
| 229 | དེ་བཞིན་གཤེགས་པ་བགྲོ་བའི་མདོ། | Tathāgatasaṃgīti sūtra | 《如來集會經》 (flagged, own wording) |
| 315 | ཕ་མའི་མདོ། | Pitṛmātṛ sūtra | 《父母經》 (flagged, own wording) |
| 345 | ཕག་མོའི་རྟོགས་པ་བརྗོད་པའི་མདོ། | Sūkarikāvadāna sūtra | 《母豬譬喻經》 (flagged, own wording) |
| 26 | ཤེར་ཕྱིན་ཉི་མའི་སྙིང་པོའི་མདོ། | Sūryagarbhaprajñāpāramitā sūtra | 《般若波羅蜜多日藏經》 (flagged, own wording) |
| 106 | དགོངས་པ་ངེས་འགྲེལ་གྱི་མདོ། | Saṃdhinirmocana sūtra | 《解深密經》 |
| 122 | འདའ་ཀ་ཡེ་ཤེས་ཀྱི་མདོ། | Atyayajñāna sūtra | 《臨終智經》 (flagged, own wording) |
| 125 | གསེར་གྱི་མདོ། | Suvarṇa sūtra | 《黃金經》 (84000 Chinese title) |
| 131 | དེ་བཞིན་གཤེགས་པའི་ཡེ་ཤེས་ཀྱི་ཕྱག་རྒྱའི་ཏིང་ངེ་འཛིན་གྱི་མདོ། | Tathāgatajñānamudrāsamādhi sūtra | 《如來智印三昧經》 (flagged, to confirm) |
| 136 | ཁྱེའུ་བཞིའི་ཏིང་ངེ་འཛིན་གྱི་མདོ། | Caturdārakasamādhi sūtra | 《四童子入定經》 (84000 Chinese title) |
| 145 | དཀོན་མཆོག་ཏ་ལ་ལའི་གཟུངས། | Ratnolkādhāraṇī | 《寶炬陀羅尼經》 (flagged, own wording) |
| 151 | སྤོབས་པའི་བློ་གྲོས་ཀྱིས་ཞུས་པའི་མདོ། | Pratibhānamatiparipṛcchā sūtra | 《辯慧所問經》 (flagged, own wording) |
| 257 | ཉི་མའི་སྙིང་པོའི་མདོ། | Sūryagarbha sūtra | 《日藏經》 (flagged, own wording) |
| 100 | སངས་རྒྱས་ཐམས་ཅད་ཀྱི་ཡུལ་ལ་འཇུག་པའི་ཡེ་ཤེས་སྣང་བའི་རྒྱན་གྱི་མདོ། | Sarvabuddhaviṣayāvatārajñānālokālaṃkāra sūtra | 《度一切諸佛境界智嚴經》 |
| 159 | ཚངས་པས་བྱིན་གྱིས་ཞུས་པའི་མདོ། | Brahmadattaparipṛcchā sūtra | 《梵施所問經》 (own wording) |
| 180 | ཆོས་ཐམས་ཅད་འབྱུང་བ་མེད་པར་བསྟན་པའི་མདོ། | Sarvadharmāpravṛttinirdeśa sūtra | 《諸法無行經》 |
| 196 | འཇམ་དཔལ་གནས་པའི་མདོ། | Mañjuśrīvihāra sūtra | 《文殊師利巡行經》 |
| 214 | རྒྱལ་པོ་ལ་གདམས་པའི་མདོ། | Rājadeśa sūtra | 《教授國王經》 (own wording) |
| 245 | ཆོས་ཀྱི་ཕུང་པོའི་མདོ། | Dharmaskandha sūtra | 《法蘊經》 (own wording) |
| 263 | ཡང་དག་པར་སྤྱོད་པའི་ཚུལ་ནམ་མཁའི་མདོག་གིས་འདུལ་བའི་བཟོད་པའི་མདོ། | Samyakcaryāvṛttagaganavarṇavinayakṣānti sūtra | 《虛空色調伏忍經》 (own wording) |
| 276 | སངས་རྒྱས་མི་སྤང་བའི་མདོ། | Buddhākṣepana sūtra | 《不捨佛經》 (own wording) |
| 310 | མི་རྟག་པ་ཉིད་ཀྱི་མདོ། | Anityatā sūtra | 《無常經》 |
| 334 | དགའ་བ་ཅན་གྱི་མདོ། | Nandika sūtra | 《出家緣經》 |

## Translation rules (from Udanavarga-rails, `tibetan-verse-translation`)
0. **84000 check (every verse, every time, before any English is written; Tenzin, 15 Dec 2026).** Open `1-SOURCES/Translations/en-toh<N>-84000.md` for the Toh. It is reference only: read it, never copy or adapt it. Use it once, to (a) find the verse and its context (who speaks, to whom, in what episode), (b) understand the meaning, including its notes (edition variants, tentative renderings), (c) see how a Western translator reads the Tibetan, and (d) take the **English title** for the Week-card heading from it (the title without "The Noble Great Vehicle Sūtra" / "The Noble Mahāyāna Sūtra"; never invent a title). Then write our own English from the Tibetan, in our own words. If the Degé Tibetan and 84000 differ (a variant reading in its notes), follow the Degé, keep our English true to it, and tell Tenzin in chat. If no 84000 file exists, say so in the candidate so the verse gets a closer check. Do this at the candidate stage and again before building the Week card; the check is part of the routine, not optional.
1. English: our own, written from the Tibetan, in the elevated style of a published verse translation, one line per Tibetan line, faithful, no added ideas. 84000 only as a reference; never copied or pasted.
2. Other languages are translated from the Tibetan with the English as guide, natural for an ordinary native reader, one verse line per Tibetan line where possible.
3. Traditional Chinese: follow `4-SYSTEM/Skills/chinese-translation-style.md` (from Week 50, Tenzin, 7 Dec 2026): one line per Tibetan line, one meter per verse (7-syllable Tibetan lines = 5 characters; 10 or more = 7), ，。 couplets, classical rhythm with everyday words, canon wording where a Chinese parallel is confirmed. The last line (《sutra title》) is unchanged. Simplified is a script conversion (opencc `t2s`, then 瞋→嗔 and 著→着).
4. Every language at most 350 characters (spaces and punctuation counted, line breaks as one space), the Tibetan source included.
5. Order: English, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian. See the language-order rule at the end of this file. Notes go in chat, not in the file. Never touch the Tibetan text, ids, dates or approval lines.
- Punctuation: in `Candidates.md` keep the Tibetan exactly as in the source. Only after Tenzin approves a verse, in the Week card, a ཚིགས་བཅད། stanza (equal-length lines) gets a double shad `།།` at the end of every line, with one exception for lines ending in ག, ཀ or ཤ (see the shad rule at the end of this file). Do not do this for ཚིགས་ལྷུག verses.

## Week names
Weeks are named `Week <YYYY>-<NN> (<Mon> <YYYY>)`: Week 2026-49 (Dec 2026) = 4 to 8 Dec 2026, then Week 2026-50 (Dec 2026), and so on. A week spanning two months takes the month with more of its days; across two years, the year with more of its days, and the number restarts at 1. File names put the year before a two-digit week number so they sort by date: `Week 2026-52 (Dec 2026)`, then `Week 2027-01 (Jan 2027)` (Tenzin, 28 Dec 2026).

- Capitals: every line of the English verse starts with a capital letter, also in the middle of a sentence (for example `Those who are never content` / `Are dissatisfied even in a heavenly palace.`), in candidates and Week notes alike. No double quotation marks in English text.
- No `~` sign anywhere: the source name is simply the last line of each verse block, with no prefix.
- No brackets and no `~` in source names; the source name is plain text on the last line of each verse block.

- **Full weeks only:** build a Week card only when every day in it has an approved verse (5 for Week 49, 7 after). With fewer approved, build nothing; keep them in Approved and tell Tenzin how many are still needed.

- **Skills live in this vault.** Run the skill from its folder in `4-SYSTEM/Skills/`, never from another copy. Save every improvement to the skill, its scripts and `3-TRANSFORMATIONS/design.md` back into the vault, and add a line to `4-SYSTEM/Skills/Changelog.md`.

## Used, rejected and held verses (same in all three traditions)
- **Used:** once a verse is dated in a Week note it is removed from `Candidates.md`. A used verse never stays in the list.
- **Used-verse check (15 Dec 2026):** `3-TRANSFORMATIONS/Vajrayana/Used Index Vajrayana.md` lists every verse dated in a Week note of this tradition (each tradition has its own index in its own folder). Before proposing candidates, and before counting approved verses, run `python3 -I 4-SYSTEM/Skills/check_used.py <vault>`; it compares the opening of each Candidates block with the index, the Week notes and `used.md`. A block reported ALREADY USED is removed and not counted. After building a Week note, run it with `--update` so the index is current. Also put 8 to 10 undecided candidates in Candidates (not only approved ones), so Tenzin has a real choice.
- **Rejected:** if Tenzin is unhappy with a verse, even after approving it or after it has a date, he types `> Rejected` under it (in Candidates or in the Week note). It moves to `3-TRANSFORMATIONS/Vajrayana/Rejected/Rejected.md` and is never proposed again. A dated verse's day is freed and refilled from Approved at the next update; with nothing approved, the day stays open until a new verse is approved.
- **On hold:** `> On hold` sends the verse back to the main pool. It is recorded in `3-TRANSFORMATIONS/Vajrayana/On Hold/Held.md` with its text and a line `Held on YYYY-MM-DD`. It is not proposed again for 60 days; after that it can come back as a candidate. `> Release` under it in Held.md brings it back sooner.
- On update Claude moves each marked block by hand into those files (adding the `Held on` date) and the scanner (`scan_bo.py`) leaves out used, Week-note and rejected verses and holds younger than 60 days.

## Commit sync (hold and reject happen on commit)
A git post-commit hook (`4-SYSTEM/hooks/post-commit`, switched on once with `git config core.hooksPath 4-SYSTEM/hooks`) runs `4-SYSTEM/Skills/commit_sync.py` after every commit. It acts on the `> On hold` and `> Rejected` marks Tenzin committed: Theravada through `build_board.py`; Mahayana and Vajrayana by moving the verse out of `Candidates.md` into `On Hold/Held.md` or `Rejected/Rejected.md`, and removing verses already dated in a Week note. A verse marked held or rejected inside a Mahayana or Vajrayana Week card is moved the same way, and its day stays in the card as `OPEN` for Claude to refill. `> Release` typed under a verse in `On Hold/Held.md` puts it back into `Candidates.md` on the next commit. It cannot approve, translate or build weeks: those need Claude, who does them when Tenzin asks. If the hook is not switched on, do the same moves by hand at the next update. Log: `.git/sync-log.txt`.

## Candidate floor and variety (all three traditions; Tenzin, 21 Dec 2026)
- **Floor:** `Candidates.md` always holds at least 8 undecided verses (aim for 10), counted WITHOUT the approved ones. Approved verses waiting never count towards the 8, and a week waiting on approvals never excuses a short list. Check at the start of every message about the board and again after every update (approval, build, hold, reject); if the list is short, top it up in the same turn, before the card or the report. It is never a note to mention for later.
- **Check:** `python3 -I 4-SYSTEM/Skills/check_used.py <vault>` prints a BOARD HEALTH line per tradition (approved, undecided, themes, sources, and whether a week can be built from the approved verses) and fails when a list is below the floor, has repeated themes or too many from one source.
- **Variety of the list:** it must let Tenzin build a good week from ANY 7 he approves, because he can only approve what is shown. All undecided candidates have different themes, also different from the themes of approved verses waiting. Vajrayana: one undecided candidate per Toh (never two from the same sūtra), at least 8 different Toh. Each candidate keeps the 84000 check (Translation rules, item 0). At least 5 different sources among the 8 to 10. Count the approved verses waiting too: when they already lean on one source, propose nothing more from it and draw on other sources. Before showing the list, run the 7-day test: whichever 7 are picked, the themes differ and no source lands on two consecutive days.
- **Before reporting a shortfall,** test the week with the variety rule above (source repeats allowed). Report a shortfall only when it is real, with the real count.
- Candidates that are prose, depend on earlier text ("he", "this", a half simile), or repeat a used verse in near-identical words are dropped before showing, never shown to make up numbers.

## Standing step: approvals become a week card
Whenever Tenzin writes about the verse board (or says he approved or committed), first check `Candidates.md` in all three traditions. Run `python3 -I 4-SYSTEM/Skills/check_used.py <vault>` and read its BOARD HEALTH lines; a tradition below the candidate floor is topped up in this same turn, before the card or the report. If a tradition has enough approved verses for a full week (5 for Week 49, 7 after; `> Approved` or `> Approve` both count), do the whole job without being asked again: first send Tenzin the list of sūtras that have no short Tibetan name yet (full Tibetan title and Sanskrit), wait for his short names, translate the verses, build the next Week card with dates, remove the used verses from Candidates, and prepare the next candidates. Tell Tenzin in a line which week card is ready. With fewer approved than a full week, build nothing and say how many more are needed.

**Language order in every Week card (all three traditions):** after the source language (Pali, Chinese or Tibetan), the translations always come in this order: English, Tibetan, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian, Thai, Burmese, Vietnamese, Marathi, Sinhala, Bengali. A tradition may have only some of these languages; keep the same relative order and skip the missing ones. Never reorder otherwise.

**Tibetan verse punctuation in the Week card (Tenzin's rule):** in a ཚིགས་བཅད། stanza every line ends with a double shad `།།`, except a line whose last letter is ག, ཀ or ཤ: there the letter itself carries the stop, so write one space and a single shad (for example `གང་དག་ཅིག །`). Apply this when building the Week card, to every line of the stanza. The source files and `Candidates.md` stay exactly as in the source. Tenzin may also fix these by hand; keep his version. Not for ཚིགས་ལྷུག verses.
